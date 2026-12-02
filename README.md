# WhatsApp-cloud-Api-assignment

# WhatsApp Cloud API Integration Using FastAPI

**Technical Assignment – WhatsApp API Developer**

**Candidate:** Neetesh Shivhare

## 1. Project Overview

This project demonstrates the integration of Meta's official WhatsApp Business Platform Cloud API with a Python FastAPI backend.

The application supports:
- Sending WhatsApp template messages.
- Sending text messages through the Cloud API.
- Receiving incoming WhatsApp messages through webhooks.
- Receiving message delivery-status notifications.
- Verifying webhook requests from Meta.
- Validating webhook signatures using the Meta App Secret.

## 2. Technologies Used

- Python 3
- FastAPI
- HTTPX
- Uvicorn
- Meta WhatsApp Business Platform Cloud API
- ngrok for local webhook testing
- Swagger UI for API testing

## 3. Project Structure

```text
whatsapp-cloud-api/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── routes/
│   │   ├── messages.py
│   │   └── webhook.py
│   └── services/
│       └── whatsapp.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 4. Installation

Clone or extract the project and open its directory.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 5. Environment Configuration

Create a `.env` file using `.env.example`.

Configure these variables:

```env
WHATSAPP_ACCESS_TOKEN=YOUR_ACCESS_TOKEN
WHATSAPP_PHONE_NUMBER_ID=YOUR_PHONE_NUMBER_ID
WHATSAPP_BUSINESS_ACCOUNT_ID=YOUR_WABA_ID
WHATSAPP_VERIFY_TOKEN=YOUR_CUSTOM_VERIFY_TOKEN
META_APP_SECRET=YOUR_META_APP_SECRET
GRAPH_API_VERSION=v25.0
```

Never commit or share the actual `.env` file.

## 6. Run the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Health check:

```text
http://127.0.0.1:8000/health
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## 7. WhatsApp Messaging

The application provides API endpoints for sending WhatsApp messages.

### Send a template message

Endpoint:

```text
POST /messages/template
```

Example request:

```json
{
  "to": "RECIPIENT_PHONE_NUMBER",
  "template_name": "hello_world",
  "language_code": "en_US"
}
```

### Send a text message

Endpoint:

```text
POST /messages/text
```

Use an eligible recipient and an open customer-service conversation window, as required by Meta's messaging rules.

## 8. Webhook Integration

The project implements two webhook endpoints:

### Webhook verification

```text
GET /webhook
```

This endpoint verifies the callback URL and verify token supplied by Meta.

### Incoming webhook events

```text
POST /webhook
```

This endpoint receives:
- Incoming WhatsApp messages.
- Message identifiers and types.
- Sent and delivered status notifications.

Webhook signature validation uses the Meta App Secret when configured.

## 9. Local Webhook Testing

For local development, expose the FastAPI server using ngrok:

```bash
ngrok http 8000
```

Configure the Meta webhook callback URL:

```text
https://YOUR-NGROK-DOMAIN/webhook
```

Use the same custom verify token configured in `.env`.

Subscribe to the `messages` webhook field in the Meta Developer Dashboard.

## 10. Testing and Results

The following tests were successfully performed:

1. FastAPI server started successfully.
2. Health endpoint returned a successful response.
3. WhatsApp template message was sent using the Cloud API.
4. Test message was successfully received on WhatsApp.
5. Meta webhook callback verification returned HTTP 200.
6. Message status notifications for `sent` and `delivered` were received.
7. Incoming WhatsApp text messages were received by the FastAPI webhook.
8. Incoming webhook requests returned HTTP 200.

## 11. Evidence

The screenshots folder contains evidence of:
- Meta WhatsApp API configuration.
- Swagger UI API testing.
- Successful outbound WhatsApp message.
- Message delivery-status notifications.
- Incoming WhatsApp webhook events.
- Meta webhook configuration.

## 12. Security Considerations

- Access tokens and App Secrets are stored in environment variables.
- Actual credentials must not be committed to source control.
- Webhook signatures should be validated using the Meta App Secret.
- Production deployments should use HTTPS and secure secret management.
- Production use requires the relevant Meta business, phone-number, and app publishing requirements.

## 13. Conclusion

This project demonstrates a working integration between the official Meta WhatsApp Business Platform Cloud API and a FastAPI backend.

Both outbound messaging and inbound webhook event reception were tested successfully using Meta's test environment.

**Developed by:** Neetesh Shivhare
