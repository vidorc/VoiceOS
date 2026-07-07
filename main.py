from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import requests, os, random

app = FastAPI(title="VoiceOS")
OLLAMA = os.getenv("OLLAMA_BASE_URL", "http://host.docker.internal:11434")
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

def llm(prompt, system=""):
    try:
        full = f"{system}\n\n{prompt}" if system else prompt
        r = requests.post(f"{OLLAMA}/api/generate", json={"model": MODEL, "prompt": full, "stream": False}, timeout=90)
        return r.json().get("response", "") if r.status_code == 200 else ""
    except: return ""

AGENTS = [
    {"id":1,"name":"Receptionist","role":"Front Desk","calls":142,"booked":38,"sentiment":4.8,"status":"Active","desc":"Answers calls, books appointments, handles inquiries 24/7","sample":"Hello, you've reached our office. How can I help you today?"},
    {"id":2,"name":"Sales Rep","role":"Outbound Sales","calls":89,"booked":22,"sentiment":4.5,"status":"Active","desc":"Qualifies leads, pitches services, schedules demos","sample":"Hi, I'm calling from VAERØX. I noticed you might be interested in our automation platform..."},
    {"id":3,"name":"Support Agent","role":"Customer Support","calls":234,"booked":0,"sentiment":4.7,"status":"Active","desc":"Resolves issues, creates tickets, escalates when needed","sample":"I understand the issue. Let me check your account and resolve this for you right away."},
    {"id":4,"name":"Collections","role":"Accounts Receivable","calls":56,"booked":12,"sentiment":4.2,"status":"Active","desc":"Payment reminders, invoice follow-ups, payment plans","sample":"This is a courtesy call regarding your outstanding invoice. Would you like to set up a payment plan?"},
    {"id":5,"name":"Survey Agent","role":"Feedback Collection","calls":178,"booked":0,"sentiment":4.9,"status":"Active","desc":"NPS surveys, satisfaction polls, review collection","sample":"Hi, we'd love your feedback on your recent visit. It'll take just 2 minutes."},
    {"id":6,"name":"Recruiter","role":"HR & Hiring","calls":45,"booked":15,"sentiment":4.6,"status":"Active","desc":"Candidate screening, interview scheduling, offer follow-ups","sample":"Thanks for applying! I'd like to schedule a quick call to discuss your background."},
]

CALLS = [
    {"id":1,"caller":"John Smith","agent":"Receptionist","duration":"02:18","intent":"Appointment","outcome":"Booked","sentiment":"😊 Positive","transcript":"AI: Hello, how can I help?\nCaller: I need to book a dental appointment.\nAI: Of course. Does tomorrow 10:30 AM work?\nCaller: Perfect.\nAI: Booked. You'll receive an SMS confirmation."},
    {"id":2,"caller":"Sarah Johnson","agent":"Sales Rep","duration":"04:32","intent":"Demo Request","outcome":"Meeting Set","sentiment":"😊 Positive","transcript":"AI: Hi Sarah, I'm calling about your inquiry...\nCaller: Yes, I'd like to see a demo.\nAI: Great. How about Thursday 2 PM?\nCaller: Works for me.\nAI: Confirmed. Calendar invite sent."},
    {"id":3,"caller":"Mike Brown","agent":"Support Agent","duration":"06:15","intent":"Technical Issue","outcome":"Resolved","sentiment":"😐 Neutral","transcript":"AI: I understand the issue with your login...\nCaller: I've tried everything.\nAI: Let me reset your credentials. Done. Check your email.\nCaller: Got it. Thanks."},
    {"id":4,"caller":"Lisa Wong","agent":"Collections","duration":"02:45","intent":"Payment","outcome":"Payment Plan","sentiment":"😊 Positive","transcript":"AI: This is a reminder about invoice #INV-452.\nCaller: I can pay half now.\nAI: That works. I've set up a payment plan.\nCaller: Thank you for understanding."},
]

@app.get("/api/dashboard-stats")
def dash_stats():
    total = sum(a["calls"] for a in AGENTS)
    booked = sum(a["booked"] for a in AGENTS)
    return {"total":total,"booked":booked,"agents":len(AGENTS),"sentiment":"4.7","saved":"42h","cost":"₹0/month","resolution":"94%"}

@app.get("/api/simulate-call")
def simulate_call(agent: str = "Receptionist"):
    r = llm(f"You are the {agent} AI voice agent. A caller just connected. Respond naturally as if answering a phone call. Under 80 words. Be professional and warm.", f"You are an AI voice agent named {agent}. You work for VAERØX, an enterprise AI company.")
    return {"agent":agent,"response":r.strip() or f"Hello, this is the {agent} at VAERØX. How can I help you today?"}

@app.get("/api/agent-stats")
def agent_stats(aid: int = 1):
    a = next((x for x in AGENTS if x["id"]==aid), AGENTS[0])
    return a

@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html","r") as f:
        return f.read()
