
import logging
import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

# Configure pipeline logging
logging.basicConfig(
    filename=os.path.join(PROJECT_ROOT, "etl_pipeline.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def send_failure_email(error):

    message = EmailMessage()
    message["Subject"] = "E-Commerce ETL Pipeline Failed"
    message["From"] = os.getenv("EMAIL_USER")
    message["To"] = os.getenv("ALERT_EMAIL")

    message.set_content(
        f"The ETL pipeline failed.\n\nError details:\n{error}"
    )

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(
                os.getenv("EMAIL_USER"),
                os.getenv("EMAIL_APP_PASSWORD")
            )
            server.send_message(message)

        logging.info("Failure alert email sent")

    except Exception:
        logging.exception("Failed to send alert email")
