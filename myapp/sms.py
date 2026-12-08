# myapp/sms.py
import requests
from django.conf import settings

def send_sms(recipients: list[str], message: str) -> dict:
    if not settings.TEXTBEE_API_KEY or not settings.TEXTBEE_DEVICE_ID:
        raise RuntimeError(
            "Set TEXTBEE_API_KEY and TEXTBEE_DEVICE_ID to use the SMS feature."
        )

    device_id = settings.TEXTBEE_DEVICE_ID
    url = "https://api.textbee.dev/api/v1/gateway/send-sms"
    headers = {
        "x-api-key": settings.TEXTBEE_API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "recipients": recipients,
        "message": message,
    }

    response = requests.post(url, json=payload, headers=headers, timeout=30)
    response.raise_for_status()
    return response.json()
