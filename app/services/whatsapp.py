import httpx
from app.config import settings

class WhatsAppAPIError(Exception):
    pass

async def _post_message(payload: dict) -> dict:
    if not settings.access_token or not settings.phone_number_id:
        raise RuntimeError("Set WHATSAPP_ACCESS_TOKEN and WHATSAPP_PHONE_NUMBER_ID in .env")

    url = f"{settings.graph_url}/{settings.phone_number_id}/messages"
    headers = {
        "Authorization": f"Bearer {settings.access_token}",
        "Content-Type": "application/json",
    }

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(url, headers=headers, json=payload)

    try:
        data = response.json()
    except ValueError:
        data = {"raw_response": response.text}

    if response.is_error:
        raise WhatsAppAPIError(f"Meta API returned HTTP {response.status_code}: {data}")
    return data

async def send_text_message(to: str, body: str) -> dict:
    return await _post_message({
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to,
        "type": "text",
        "text": {"preview_url": False, "body": body},
    })

async def send_template_message(to: str, template_name: str = "hello_world",
                                language_code: str = "en_US") -> dict:
    return await _post_message({
        "messaging_product": "whatsapp",
        "to": to,
        "type": "template",
        "template": {
            "name": template_name,
            "language": {"code": language_code},
        },
    })
