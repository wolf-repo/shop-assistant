from fastapi import FastAPI

app = FastAPI(
    title="Smart Sales Assistant",
    description="Independent AI Sales Assistant for Online Stores",
    version="0.1.0",
)

@app.get("/")
def home():
    return {
        "message": "Smart Sales Assistant is running",
        "status": "ok",
        "version": "0.1.0",
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
