import { useState } from 'react'
import axios from 'axios'

function App() {
  // State variables
  const [handle, setHandle] = useState("")
  const [problem, setProblem] = useState(null)
  const [loading, setLoading] = useState(false)
  const [statusMsg, setStatusMsg] = useState("")
  const [isSolved, setIsSolved] = useState(false)

  // Backend URL (Port 8000)
  const API_BASE = "http://127.0.0.1:8000"

  // 1. Database Sync (Agar DB khali ho to)
  const syncDB = async () => {
    setLoading(true)
    setStatusMsg("Syncing problems from Codeforces...")
    try {
      const res = await axios.post(`${API_BASE}/sync-problems?limit=50`)
      alert(res.data.message)
      setStatusMsg("")
    } catch (err) {
      alert("Sync Failed! Backend check karein.")
    }
    setLoading(false)
  }

  // 2. Random Problem Lana
  const getProblem = async () => {
    setLoading(true)
    setProblem(null)
    setStatusMsg("")
    setIsSolved(false)
    
    try {
      const res = await axios.get(`${API_BASE}/problem/random`)
      setProblem(res.data)
    } catch (err) {
      console.error(err)
      setStatusMsg("❌ Error: No problem found. Click 'Sync Data' first.")
    }
    setLoading(false)
  }

  // 3. Status Check Karna (Verification)
  const checkStatus = async () => {
    if (!handle) {
      alert("Pehle apna Codeforces Handle daalein!")
      return
    }
    setStatusMsg("Checking status...")

    try {
      const res = await axios.get(`${API_BASE}/battle/check-status`, {
        params: {
          handle: handle,
          contest_id: problem.contest_id,
          index: problem.index
        }
      })

      // Backend se jo message aayega wo dikhayenge
      setStatusMsg(res.data.message)
      
      if (res.data.solved) {
        setIsSolved(true)
      } else {
        setIsSolved(false)
      }

    } catch (err) {
      setStatusMsg("❌ Server Error connecting to Codeforces API")
    }
  }

  return (
    <div style={{ fontFamily: 'sans-serif', textAlign: 'center', padding: '20px', maxWidth: '600px', margin: '0 auto' }}>
      
      <h1>🧪 ByteBattle Tester</h1>
      
      {/* Admin Controls */}
      <div style={{ marginBottom: '20px', padding: '10px', background: '#f0f0f0', borderRadius: '8px' }}>
        <p style={{ fontSize: '12px', margin: '0 0 10px 0' }}>First time setup?</p>
        <button onClick={syncDB} disabled={loading} style={{ cursor: 'pointer', padding: '5px 10px' }}>
          🔄 Sync Data (Load Problems)
        </button>
      </div>

      <hr />

      {/* User Inputs */}
      <div style={{ margin: '20px 0' }}>
        <input 
          type="text" 
          placeholder="Enter Codeforces Handle (e.g. tourist)" 
          value={handle}
          onChange={(e) => setHandle(e.target.value)}
          style={{ padding: '10px', width: '60%', fontSize: '16px' }}
        />
        <br /><br />
        <button 
          onClick={getProblem} 
          disabled={loading} 
          style={{ 
            padding: '10px 20px', 
            fontSize: '16px', 
            background: '#007bff', 
            color: 'white', 
            border: 'none', 
            borderRadius: '5px',
            cursor: 'pointer'
          }}
        >
          {loading ? "Loading..." : "Get Random Problem 🎲"}
        </button>
      </div>

      {/* Problem Display Area */}
      {problem && (
        <div style={{ border: '2px solid #333', borderRadius: '10px', padding: '20px', marginTop: '20px', background: isSolved ? '#d4edda' : 'white' }}>
          
          <h2 style={{ margin: '0' }}>{problem.index}. {problem.name}</h2>
          <p>Rating: <strong>{problem.rating}</strong> | Tags: {problem.tags}</p>
          
          <a 
            href={`https://codeforces.com/contest/${problem.contest_id}/problem/${problem.index}`} 
            target="_blank" 
            rel="noreferrer"
            style={{ 
              display: 'inline-block', 
              padding: '12px 24px', 
              background: '#28a745', 
              color: 'white', 
              textDecoration: 'none', 
              borderRadius: '5px',
              fontWeight: 'bold',
              marginBottom: '20px'
            }}
          >
            Open in Codeforces 🚀
          </a>

          <div style={{ borderTop: '1px solid #ccc', paddingTop: '20px' }}>
            <p style={{ fontStyle: 'italic', fontSize: '14px' }}>
              Solve karne ke baad yahan click karein:
            </p>
            <button 
              onClick={checkStatus} 
              style={{ 
                padding: '10px 20px', 
                fontSize: '16px', 
                background: 'orange', 
                color: 'white', 
                border: 'none', 
                borderRadius: '5px',
                cursor: 'pointer'
              }}
            >
              Check Status 🕵️‍♂️
            </button>
            
            {/* Status Message */}
            {statusMsg && (
              <h3 style={{ 
                color: isSolved ? 'green' : 'red', 
                marginTop: '15px',
                padding: '10px',
                background: isSolved ? '#e6fffa' : '#fff5f5',
                borderRadius: '5px'
              }}>
                {statusMsg}
              </h3>
            )}
          </div>

        </div>
      )}

      {!problem && statusMsg && <p style={{color: 'red'}}>{statusMsg}</p>}

    </div>
  )
}

export default App