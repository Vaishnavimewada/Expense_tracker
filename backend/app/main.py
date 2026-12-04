
from fastapi import FastAPI
from app.routes.expense_routes import router as expense_router
from app.routes.user_routes import router as user_router
from app.routes.budget_routes import router as budget_router

app = FastAPI(
    title="AI Expense Tracker API",
    description="An intelligent expense management system powered by ML and NLP",
    version="1.0.0"
)

app.include_router(expense_router)
app.include_router(user_router)
app.include_router(budget_router)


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
