"""FastAPI app: one endpoint that triages a support ticket."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.triage import triage_ticket

app = FastAPI(title="Support Ticket Triage API")


class TicketIn(BaseModel):
    text: str = Field(min_length=1, description="The customer's support message")


class TicketOut(BaseModel):
    category: str
    priority: str
    summary: str
    suggested_reply: str
    source: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/triage", response_model=TicketOut)
def triage(ticket: TicketIn) -> dict:
    return triage_ticket(ticket.text)
