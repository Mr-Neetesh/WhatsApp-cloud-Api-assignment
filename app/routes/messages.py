from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.whatsapp import (
    send_text_message, send_template_message, WhatsAppAPIError
)

router = APIRouter(prefix="/messages", tags=["messages"])

class TextMessageRequest(BaseModel):
    # International format, digits only, e.g. 919876543210
    to: str = Field(pattern=r"^[1-9][0-9]{7,14}$")
    body: str = Field(min_length=1, max_length=4096)

class TemplateMessageRequest(BaseModel):
    to: str = Field(pattern=r"^[1-9][0-9]{7,14}$")
    template_name: str = "hello_world"
    language_code: str = "en_US"

@router.post("/text")
async def send_text(request: TextMessageRequest):
    try:
        return await send_text_message(request.to, request.body)
    except WhatsAppAPIError as exc:
        raise HTTPException(status_code=502, detail=str(exc))
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.post("/template")
async def send_template(request: TemplateMessageRequest):
    try:
        return await send_template_message(
            request.to, request.template_name, request.language_code
        )
    except WhatsAppAPIError as exc:
        raise HTTPException(status_code=502, detail=str(exc))
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc))
