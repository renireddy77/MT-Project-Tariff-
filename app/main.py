# app/main.py
from fastapi import FastAPI
from app.routes import chatbot_routes

# Create FastAPI app
app = FastAPI(
    title="Tariff Management Chatbot",
    version="1.0.0",
    description="AI-based assistant for tariffs, HTS codes, sourcing, and more"
)

# Mount all chatbot routes with /api prefix
app.include_router(chatbot_routes.router, prefix="/api")