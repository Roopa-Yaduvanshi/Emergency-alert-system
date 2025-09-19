import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from twilio.rest import Client
from settings import settings

def send_email(to_email: str, subject: str, message: str):
    try:
        msg = MIMEMultipart()
        msg["From"] = settings.EMAIL_USER
        msg["To"] = to_email
        msg["Subject"] = subject

        msg.attach(MIMEText(message, "plain"))

        with smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.EMAIL_USER, settings.EMAIL_PASS)
            server.sendmail(settings.EMAIL_USER, to_email, msg.as_string())
        return True
    except Exception as e:
        print(f"❌ Email error: {e}")
        return False

def send_sms(to_phone: str, message: str):
    try:
        client = Client(settings.TWILIO_SID, settings.TWILIO_AUTH_TOKEN)
        print("Sending SMS...")
        print(message)
        print(to_phone)
        print(settings.TWILIO_PHONE)
        print(settings.TWILIO_AUTH_TOKEN)
        print(settings.TWILIO_SID)
        print("Twilio client created")
        client.messages.create(
            body=message,
            from_=settings.TWILIO_PHONE,
            to=to_phone
        )
        return True
    except Exception as e:
        print(f"❌ SMS error: {e}")
        return False
