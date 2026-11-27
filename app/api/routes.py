import json

from fastapi import APIRouter, HTTPException
from app.ticket.tickets import Ticket
from app.ticket_analyzer.ticket_analyzer import analyze_ticket
from groq import Groq
import os


router = APIRouter()

@router.get("/healthy")
async def healthy():
    return {"status": "healthy"}

@router.get("/model_health")
def health_check():

    try:
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))

        # Vérifier l'accès à l'API Groq
        client.models.list()

        return {
            "status": "healthy",
            "api": "online",
            "llm": "online"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "api": "online",
                "llm": "unavailable"
            }
        )

@router.post("/api/v1/tickets/analyze")
def analyze_ticket_endpoint(ticket: Ticket):
    response_llm = analyze_ticket(ticket.model_dump(mode="json"))
    if not response_llm:
        raise HTTPException(status_code=500, detail="Error analyzing ticket")
    return response_llm


