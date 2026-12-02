import logging
from fastapi import FastAPI
from app.routes.messages import router as messages_router
from app.routes.webhook import router as webhook_router

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title="WhatsApp Cloud API Assignment",
    description="FastAPI integration with Meta's official WhatsApp Cloud API",
    version="1.0.0",
)

app.include_router(messages_router)
app.include_router(webhook_router)

@app.get("/health")
async def health():
    return {"status": "ok"}
