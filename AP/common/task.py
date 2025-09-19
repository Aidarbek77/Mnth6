from celery import shared_task
from django.core.mail import send_mail

@shared_task
def save_data_task(data):
    # Example for .delay()
    with open("data.txt", "a") as f:
        f.write(f"{data}\n")

@shared_task
def scheduled_task():
    # Example for crontab
    print("Scheduled task running...")

@shared_task
def send_email_task(subject, message, to):
    send_mail(subject, message, "from@example.com", [to])
