# WhatsApp Cloud API Assignment

A FastAPI backend using **Meta's official WhatsApp Business Platform Cloud API**.
No WhatsApp Web automation, QR bots, or reverse-engineered APIs are used.

## Open-source tools and libraries

- FastAPI – REST API and webhook server
- HTTPX – asynchronous HTTP client for Meta Graph API
- Uvicorn – ASGI development server
- Postman – API testing (desktop client)
- ngrok – temporary public HTTPS URL for local webhook testing

## Requirements

- Python 3.10+
- A Meta Developer app with the WhatsApp product/use case configured
- Meta test phone number and Phone Number ID
- Access token
- A recipient number added to the Meta test-number allowlist
- ngrok account for webhook testing

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and fill in the credentials locally. Never commit `.env` or share
access tokens/App Secrets. The token shown in any accidentally shared screenshot
should be rotated before use.

`WHATSAPP_VERIFY_TOKEN` is a random string you create yourself. `META_APP_SECRET`
is available in your Meta app settings. Keep both private.

## Run the backend

```powershell
uvicorn app.main:app --reload
```

- Health: http://127.0.0.1:8000/health
- Interactive API docs: http://127.0.0.1:8000/docs

## Send a template message

Use the `hello_world` template available in the Meta test setup:

**POST** `http://127.0.0.1:8000/messages/template`

```json
{
  "to": "919876543210",
  "template_name": "hello_world",
  "language_code": "en_US"
}
```

Replace the example recipient with an allowed test recipient number, country
code included and digits only. A successful response contains a WhatsApp
message ID, commonly under `messages[0].id`. This confirms API acceptance; check
the recipient's WhatsApp device and webhook status for delivery confirmation.

## Send a text message

**POST** `http://127.0.0.1:8000/messages/text`

```json
{
  "to": "919876543210",
  "body": "Hello! This message was sent through my FastAPI integration."
}
```

Free-form text generally requires an open customer-service conversation window.
For an initial business-initiated conversation, use an approved message template.

## Webhook setup

1. Start the backend.
2. In another terminal, run `ngrok http 8000`.
3. Copy the HTTPS forwarding URL, for example `https://YOUR-SUBDOMAIN.ngrok-free.app`.
4. In Meta App Dashboard, open WhatsApp > Configuration (or Webhooks).
5. Set callback URL to `https://YOUR-SUBDOMAIN.ngrok-free.app/webhook`.
6. Set Verify Token to the exact `WHATSAPP_VERIFY_TOKEN` value from `.env`.
7. Complete verification and subscribe to the `messages` webhook field.
8. Send a WhatsApp message from an allowed test recipient to the Meta test number.
9. Inspect the FastAPI terminal logs for incoming message and status events.

The webhook GET route implements Meta's challenge verification. The POST route
validates `X-Hub-Signature-256` when `META_APP_SECRET` is configured and logs
incoming message identifiers/types and delivery statuses without logging
message bodies or credentials.

## Testing checklist

- [ ] `GET /health` returns `{"status":"ok"}`
- [ ] `POST /messages/template` returns a message ID
- [ ] Template message arrives on recipient's WhatsApp
- [ ] Webhook callback URL verifies successfully
- [ ] Incoming message event appears in backend logs
- [ ] Delivery status event appears in backend logs

## Security notes

- Do not commit `.env`.
- Do not put access tokens in source code, screenshots, README, or GitHub.
- Use a long random webhook verify token.
- Configure `META_APP_SECRET` to validate webhook signatures.
- Use a production secret manager and HTTPS deployment beyond local testing.

## Integration summary

FastAPI exposes REST endpoints. The messaging service sends authenticated HTTPS
requests to Meta's Graph API at
`/{PHONE_NUMBER_ID}/messages`. Meta returns a message ID when the request is
accepted. Meta sends inbound messages and message-status events to the configured
webhook. The webhook verifies the callback and processes the event payload.
