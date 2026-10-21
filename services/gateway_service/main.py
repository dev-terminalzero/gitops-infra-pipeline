from fastapi import FastAPI

app = FastAPI(title="Gateway Service", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "healthy", "service": "gateway-service"}

@app.get("/docs")
def docs_proxy():
    return {"docs": "OpenAPI Gateway Specs Active"}