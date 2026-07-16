from fastapi import FastAPI

from app.api.auth import router as auth_router

app.include_router(auth_router)

app = FastAPI(
    title="Business Process Management System",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "Business Process Management System API"}


@app.get("/health")
def health():
    return {"status": "ok"}