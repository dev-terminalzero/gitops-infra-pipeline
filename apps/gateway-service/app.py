from fastapi import FastAPI, Response, status
import os

app = FastAPI(title="API Gateway Microservice", version="2.0.0")

@app.get("/healthz", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "healthy", "service": "gateway-service", "version": os.getenv("APP_VERSION", "2.0.0")}

@app.get("/ready", status_code=status.HTTP_200_OK)
def readiness_check():
    return {"status": "ready"}

@app.get("/api/v1/gateway/routes")
def list_routes():
    return {"routes": ["/api/v1/auth", "/api/v1/salary", "/api/v1/rag"]}