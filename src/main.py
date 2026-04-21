from fastapi import FastAPI

app = FastAPI(title="Git Access Lab")

@app.get("/")
def root():
    return {"message": "Git Access Lab API"}

@app.get("/health")
def health():
    return {"status": "ok"}