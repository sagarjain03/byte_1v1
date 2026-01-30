import cloudscraper
from bs4 import BeautifulSoup
import time

scraper = cloudscraper.create_scraper()

def get_problem_content(contest_id, index):
    """
    Ek specific problem ke andar jakar uska HTML uthata hai.
    """
    url = f"https://codeforces.com/problemset/problem/{contest_id}/{index}"
    try:
        print(f"Scraping Content: {url}")
        resp = scraper.get(url)
        if resp.status_code != 200: return None
        
        soup = BeautifulSoup(resp.text, "lxml")
        problem_statement = soup.find("div", class_="problem-statement")
        
        if problem_statement:
           
            for img in problem_statement.find_all("img"):
                if img.get("src") and img["src"].startswith("/"):
                    img["src"] = f"https://codeforces.com{img['src']}"
            return str(problem_statement)
        return None
    except Exception as e:
        print(f"Error scraping content: {e}")
        return None

def scrape_problemset_page(page=1):
    """
    Problemset ke main page se list uthata hai.
    Returns: List of dicts (metadata only)
    """
    url = f"https://codeforces.com/problemset/page/{page}?order=BY_RATING_ASC" 
    print(f"Scraping Page: {url}")
    
    resp = scraper.get(url)
    if resp.status_code != 200:
        print("Failed to load problemset page")
        return []

    soup = BeautifulSoup(resp.text, "lxml")
    table = soup.find("table", class_="problems")
    
    if not table: return []

    problems_data = []
    rows = table.find_all("tr")[1:] # Pehli row header hoti hai, usse chhod do

    for row in rows:
        cols = row.find_all("td")
        if len(cols) < 5: continue

        # 1. ID aur Name nikalna
        link_tag = cols[0].find("a")
        id_str = link_tag.text.strip() # Ex: "4A"
        
        # ID ko split karna (4 aur A mein)
        import re
        match = re.match(r"(\d+)([A-Z]+)", id_str)
        if not match: continue
        contest_id = int(match.group(1))
        index = match.group(2)

        name_tag = cols[1].find("div").find("a")
        name = name_tag.text.strip()
        
        # Tags nikalna
        tags_div = cols[1].find_all("div")[1]
        tags = [t.text.strip() for t in tags_div.find_all("a")]
        tags_str = ",".join(tags)

        # Rating nikalna
        rating_text = cols[3].text.strip()
        rating = int(rating_text) if rating_text else 0

        problems_data.append({
            "contest_id": contest_id,
            "index": index,
            "name": name,
            "rating": rating,
            "tags": tags_str
        })
    
    return problems_data