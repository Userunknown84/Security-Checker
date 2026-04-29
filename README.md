## 🔐 AI Security URL Checker

An AI-powered URL Security Checker built with Streamlit, MongoDB, VirusTotal API, and Google Gemini AI.
Users can register/login and analyze URLs to detect whether they are SAFE, WARNING, or DANGER.

---
## Deployment Link: https://security-checker-smoo.onrender.com/
---

## 🚀 Features

->🔑 User Authentication (Register & Login)
->🔒 Password hashing using bcrypt
->🌐 URL validation
->🛡️ VirusTotal API integration (malware detection)
->🤖 Gemini AI integration (intelligent reasoning)
->🐳 Fully Dockerized setup
->🎯 Clean UI using Streamlit

---

## 🛠️ Tech Stack

->Frontend/UI: Streamlit
->Backend: Python
->Database: MongoDB
->Security: bcrypt
->APIs:
    ->VirusTotal API
    ->Google Gemini API

---

## ⚙️ Environment Setup (Secrets)
Create file:
        .streamlit/secrets.toml

Add your keys:
        MONGO_URI = "mongodb://mongo:27017"
        VT_API_KEY = "your_virustotal_api_key"
        GEMINI_API_KEY = "your_gemini_api_key"

---

## 🐳 Docker Setup

📌 docker-compose.yml

version: "3.9"

services:
  mongo:
    image: mongo
    container_name: mongo-db
    ports:
      - "27017:27017"

  app:
    build: .
    container_name: streamlit-app
    ports:
      - "8501:8501"
    depends_on:
      - mongo

---

📌 Dockerfile

FROM python:3.11

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Copy secrets
COPY .streamlit /app/.streamlit

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]

---

## 🚀 Run the Project

docker-compose up --build

---

## 🌐 Access the App

->Local: http://localhost:8501
->Network: http://<your-ip>:8501

---

## How It Works

1. User registers or logs in
2. User enters a URL
3. System:
    1. Validates URL
    2. Sends it to VirusTotal
    3. Gets scan results
    4. Sends results + URL to Gemini AI
4. AI returns:

-> Example Output
STATUS: SAFE  
REASON: No malicious activity detected by VirusTotal

---

## 💡 Future Improvements

->🔍 Content-based scam detection
->📊 Scan history dashboard
->🧠 ML phishing detection model
->🌍 Metadata & domain analysis
->🔐 JWT authentication

---

👨‍💻 Author

Aditya Sharma
