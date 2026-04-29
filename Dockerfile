FROM python:3.11-slim

WORKDIR /app

# pehle requirements copy karo (cache use hoga)
COPY requirements.txt .
RUN pip install --no-cache-dir --default-timeout=1000 -r requirements.txt

# phir baaki code copy karo
COPY . .

EXPOSE 8501

CMD ["streamlit","run","app.py","--server.address=0.0.0.0"]