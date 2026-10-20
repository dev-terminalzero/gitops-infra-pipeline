from fastapi import FastAPI, Response, status
import os

app = FastAPI(title="Auth Microservice", version="1.2.0")

@app.get("/healthz", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "healthy", "service": "auth-service", "version": os.getenv("APP_VERSION", "1.2.0")}

@app.get("/ready", status_code=status.HTTP_200_OK)
def readiness_check(response: Response):
    is_ready = os.getenv("READINESS_FLAG", "true").lower() == "true"
    if not is_ready:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {"status": "not_ready"}
    return {"status": "ready"}

@app.get("/api/v1/auth/verify")
def verify_token():
    return {"authenticated": True, "user_id": "usr_99823", "role": "admin"}