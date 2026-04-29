import bcrypt
import requests
import streamlit as st
from pymongo import MongoClient
import os

MONGO_URI = os.getenv("MONGO_URI")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")    
client = MongoClient(MONGO_URI)
users = client["ai_security"]["users"]

def h(p):
    return bcrypt.hashpw(p.encode(), bcrypt.gensalt())

def reg(u,p):
    if users.find_one({"username":u}): return False
    users.insert_one({"username":u,"password":h(p)})
    return True

def log(u,p):
    x = users.find_one({"username":u})
    return x and bcrypt.checkpw(p.encode(), x["password"])

def run(url):
    from urllib.parse import urlparse
    if not urlparse(url).scheme in ("http","https"): return "DANGER: Invalid URL"
    vt = requests.get(f"https://www.virustotal.com/api/v3/urls/{__import__('base64').urlsafe_b64encode(url.encode()).rstrip(b'=').decode()}",headers={"x-apikey":os.getenv("VT_API_KEY")})
    vt_stats = vt.json().get("data",{}).get("attributes",{}).get("last_analysis_stats",{})
    prompt = f"URL: {url}. VirusTotal scan: {vt_stats}. Output only STATUS: SAFE/WARNING/DANGER and REASON in 2 lines."
    ep = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}"
    r = requests.post(ep,json={"contents":[{"parts":[{"text":prompt}]}]})
    try: return r.json()["candidates"][0]["content"]["parts"][0]["text"]
    except: return "ERROR"

st.set_page_config(page_title="AI Security Checker")

if "u" not in st.session_state: st.session_state.u=None

if not st.session_state.u:
    t1,t2 = st.tabs(["Login","Register"])
    with t1:
        u = st.text_input("Username", key="lu")
        p = st.text_input("Password",type="password", key="lp")
        if st.button("Login"):
            if log(u,p):
                st.session_state.u=u
                st.rerun()
            else: st.error("Invalid")
    with t2:
        u = st.text_input("New Username", key="ru")
        p = st.text_input("New Password",type="password", key="rp")
        if st.button("Register"):
            if reg(u,p): st.success("Done")
            else: st.error("Exists")
else:
    st.success("Welcome "+st.session_state.u)
    url = st.text_input("Paste URL")
    if st.button("Check"):
        if url:
            r = run(url)
            if "SAFE" in r: st.success(r)
            elif "WARNING" in r: st.warning(r)
            elif "DANGER" in r: st.error(r)
            else: st.info(r)
    if st.button("Logout"):
        st.session_state.u=None
        st.rerun()



