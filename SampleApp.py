from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "FastAPI Running"
    }

@app.get("/health")
def health():
    return {
        "status": "UP",
        "time": str(datetime.now())
    }

@app.get("/version")
def version():
    return {
        "application": "SampleApp",
        "version": "1.0"
    }