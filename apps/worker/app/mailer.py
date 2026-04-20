import logging
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

log = logging.getLogger(__name__)


def send_email(to: str, subject: str, html: str) -> bool:
    host = os.getenv("SMTP_HOST")
    if not host:
        log.info("smtp not configured; would send", extra={"to": to, "subject": subject})
        return True
    msg = MIMEMultipart("alternative")
    msg["From"] = os.getenv("EMAIL_FROM", "hello@clariscribe.app")
    msg["To"] = to
    msg["Subject"] = subject
    msg.attach(MIMEText(html, "html"))
    with smtplib.SMTP(host, int(os.getenv("SMTP_PORT", "587"))) as s:
        s.starttls()
        user, pw = os.getenv("SMTP_USER"), os.getenv("SMTP_PASSWORD")
        if user:
            s.login(user, pw or "")
        s.send_message(msg)
    return True
