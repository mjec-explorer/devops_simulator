from fastapi import FastAPI
from prometheus_client import Counter, generate_latest
from starlette.responses import Response

app = FastAPI()

requests_total = Counter("requests_total", "Total number of HTTP requests")

@app.get("/")
def root():
    requests_total.inc()
    return {"status": "ok", "service": "devops-simulator"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")

