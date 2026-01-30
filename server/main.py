from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.sql.expression import func
import database
import httpx  # API calls ke liye zaroori hai
import time

app = FastAPI()

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 1. SETUP: Problems Fetch karna (Admin Only) ---
@app.post("/sync-problems")
async def sync_problems_from_cf(limit: int = 100, db: Session = Depends(database.get_db)):
    """
    Codeforces API se problems layega aur Database mein save karega.
    Scraping ki zaroorat nahi hai.
    """
    url = "https://codeforces.com/api/problemset.problems"
    
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.get(url)
            data = resp.json()
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"API Error: {str(e)}")

    if data["status"] != "OK":
        raise HTTPException(status_code=400, detail="Codeforces API Failed")

    problems = data["result"]["problems"]
    count = 0
    
    
    for p in problems:
       
        if "rating" not in p: 
            continue
            
        # Duplicate check
        exists = db.query(database.Problem).filter_by(contest_id=p["contestId"], index=p["index"]).first()
        
        if not exists:
            new_prob = database.Problem(
                contest_id=p["contestId"],
                index=p["index"],
                name=p["name"],
                rating=p["rating"],
                tags=",".join(p.get("tags", []))
            )
            db.add(new_prob)
            count += 1
            
            # Limit cross hone par ruk jao
            if count >= limit:
                break
    
    db.commit()
    return {"message": f"Successfully synced {count} problems."}


# --- 2. BATTLE: Random Problem Dena ---
@app.get("/problem/random")
def get_random_problem(min_rating: int = 800, max_rating: int = 1200, db: Session = Depends(database.get_db)):
    """
    Database se random problem uthata hai.
    """
    problem = db.query(database.Problem).filter(
        database.Problem.rating >= min_rating,
        database.Problem.rating <= max_rating
    ).order_by(func.random()).first()

    if not problem:
        raise HTTPException(status_code=404, detail="No problem found. Please run /sync-problems first.")
    
    return problem

# Isse replace karein main.py mein
@app.get("/battle/check-status")
async def check_submission(handle: str, contest_id: int, index: str):
    """
    Simplified Check: Sirf ye dekhta hai ki user ne problem solve ki hai ya nahi.
    Error details (Compilation Error, etc.) ignore karta hai.
    """
    url = f"https://codeforces.com/api/user.status?handle={handle}&from=1&count=50"
    
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.get(url)
            data = resp.json()
        except Exception:
            return {"solved": False, "message": "API Error"}

    if data["status"] != "OK":
        return {"solved": False, "message": "User not found"}

    current_time = int(time.time())

    # Saare submissions check karo (Newest to Oldest)
    for sub in data["result"]:
        prob = sub.get("problem", {})
        
        # 1. Match Problem
        if prob.get("contestId") == contest_id and prob.get("index") == index:
            
            # 2. Sirf "OK" (Accepted) dhundo. Baaki errors (WA, TLE) ignore karo.
            if sub.get("verdict") == "OK":
                
                # 3. Time Check (1 Hour limit)
                if current_time - sub.get("creationTimeSeconds") < 3600:
                    return {"solved": True, "message": "✅ Solved!"}
    
    # Agar loop khatam ho gaya aur 'OK' nahi mila
    return {"solved": False, "message": "❌ Not solved yet."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)