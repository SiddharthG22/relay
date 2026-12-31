from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
from .agent import investigate, AgentConfigurationError
from .security import DEMO_USERS

app = FastAPI(title="Relay", version="0.1.0",
              description="Authorization-aware enterprise incident workflow agent")

class InvestigationRequest(BaseModel):
    request: str = Field(min_length=10, max_length=4000)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/investigate")
def run_investigation(body: InvestigationRequest, x_demo_user: str = Header(default="alice")):
    principal = DEMO_USERS.get(x_demo_user)
    if principal is None:
        raise HTTPException(status_code=401, detail="Unknown demo user")
    if principal.role == "guest":
        raise HTTPException(status_code=403, detail="User has no incident-data access")
    try:
        return investigate(body.request, principal)
    except AgentConfigurationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
