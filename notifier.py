# notifier.py
from twilio.rest import Client

# ✅ Twilio credentials
ACCOUNT_SID = ""
AUTH_TOKEN = ""

client = Client(ACCOUNT_SID, AUTH_TOKEN)

TO_NUMBER = ""
FROM_NUMBER = ""  # Twilio Sandbox


def send_whatsapp(message: str):
    """
    Send a WhatsApp message using Twilio.
    Called directly from watchdog.py
    """
    msg = client.messages.create(
        body=message,
        from_=FROM_NUMBER,
        to=TO_NUMBER
    )

    print("📲 WhatsApp alert sent")
    print("SID:", msg.sid)
    print("Status:", msg.status)

    return msg.sid


# Optional test
if __name__ == "__main__":
    send_whatsapp("✅ Test successful!\nTwilio WhatsApp integration is working.")
