
from fastapi import FastAPI

app = FastAPI(
    title="AI Expense Tracker API",
    description="An intelligent expense management system powered by ML and NLP",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Expense Tracker API!",
        "status": "Running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
