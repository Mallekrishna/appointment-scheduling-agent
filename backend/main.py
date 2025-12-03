# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api import calendly_integration, chat  # 👈 important: backend.api


app = FastAPI(title="Appointment Scheduling Agent")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers register cheyyadam
app.include_router(calendly_integration.router, prefix="/api")
app.include_router(chat.router, prefix="/api")  # 👈 /api/chat POST ikkade create avtundi


@app.get("/health")
def health_check():
    return {"status": "ok"}
