from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Auth Service", version="1.0.0")

class LoginRequest(BaseModel):
    username: str
    password: str

@app.get("/health")
def health():
    return {"status": "healthy", "service": "auth-service"}

@app.post("/login")
def login(req: LoginRequest):
    if req.username == "admin" and req.password == "secret":
        return {"token": "jwt-token-ok"}
    raise HTTPException(status_code=401, detail="Invalid credentials")