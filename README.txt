STEPS TO RUN PROJECT

1) Install Python 3.10+

2) Install Docker + Docker Compose

3) Start TestLink
   docker compose up -d

4) Install Python libraries
   pip install -r requirements.txt

5) Start FastAPI
   uvicorn fastapi_app:app --reload

6) Open browser
   http://127.0.0.1:8000/docs
