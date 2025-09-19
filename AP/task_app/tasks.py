# tasks_app/tasks.py
from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

@shared_task
def generate_report(user_id):
    """
    Пример задачи, которую можно вызвать .delay()
    Сохраняет/логирует простую заметку.
    """
    # В реале — генерируем PDF/CSV и сохраняем в S3 или БД
    logger.info(f"Generating report for user {user_id} at {datetime.utcnow().isoformat()}")
    return {"user": user_id, "generated_at": datetime.utcnow().isoformat()}


@shared_task
def daily_cleanup_task():
    """
    Задача, которая запускается по расписанию (crontab через celery beat).
    Например, удаляет старые временные записи.
    """
    logger.info("Running daily cleanup task")
    # пример: product cleanup - удаляем продукты старше N дней (реализуйте по нужде)
    return "cleanup done"


@shared_task
def send_otp_email(email, code):
    """
    Пример использования SMTP: отправляем письмо с кодом.
    """
    subject = "Ваш код подтверждения"
    message = f"Ваш код: {code}. Он действителен 5 минут."
    from_email = settings.DEFAULT_FROM_EMAIL
    recipient_list = [email]
    send_mail(subject, message, from_email, recipient_list, fail_silently=False)
    return True
