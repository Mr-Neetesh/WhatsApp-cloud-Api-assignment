import hashlib
import hmac
import json
import logging
from fastapi import APIRouter, Request, HTTPException, Query
from fastapi.responses import PlainTextResponse
from app.config import settings

router = APIRouter(tags=["webhook"])
logger = logging.getLogger("whatsapp.webhook")

@router.get("/webhook")
async def verify_webhook(
    mode: str = Query(default="", alias="hub.mode"),
    verify_token: str = Query(default="", alias="hub.verify_token"),
    challenge: str = Query(default="", alias="hub.challenge"),
):
    if mode == "subscribe" and settings.verify_token and hmac.compare_digest(
        verify_token, settings.verify_token
    ):
        return PlainTextResponse(challenge, status_code=200)
    raise HTTPException(status_code=403, detail="Webhook verification failed")

@router.post("/webhook")
async def receive_webhook(request: Request):
    raw_body = await request.body()

    # Verify Meta's signature when an App Secret is configured.
    if settings.app_secret:
        supplied = request.headers.get("X-Hub-Signature-256", "")
        expected = "sha256=" + hmac.new(
            settings.app_secret.encode("utf-8"),
            raw_body,
            hashlib.sha256,
        ).hexdigest()
        if not hmac.compare_digest(supplied, expected):
            raise HTTPException(status_code=401, detail="Invalid webhook signature")

    try:
        payload = json.loads(raw_body)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    # Keep logs useful but avoid logging credentials or full message content.
    for entry in payload.get("entry", []):
        for change in entry.get("changes", []):
            value = change.get("value", {})
            for message in value.get("messages", []):
                logger.info(
                    "Incoming WhatsApp message: from=%s id=%s type=%s",
                    message.get("from"), message.get("id"), message.get("type")
                )
            for status in value.get("statuses", []):
                logger.info(
                    "Message status: id=%s status=%s recipient=%s",
                    status.get("id"), status.get("status"), status.get("recipient_id")
                )

    return {"status": "received"}
