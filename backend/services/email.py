import smtplib
from email.mime.text import MIMEText

from backend.config import settings


def send_reset_email(to: str, reset_link: str) -> None:
    body = (
        "You requested a password reset for Video Max.\n\n"
        f"Click the link below to reset your password (valid for 1 hour):\n{reset_link}\n\n"
        "If you did not request this, you can safely ignore this email."
    )
    msg = MIMEText(body, "plain")
    msg["Subject"] = "Reset your Video Max password"
    msg["From"] = settings.EMAIL_FROM
    msg["To"] = to

    with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
        server.starttls()
        server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
        server.sendmail(settings.EMAIL_FROM, [to], msg.as_string())
