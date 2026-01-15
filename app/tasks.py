import logging
import time
from django.db import transaction
from celery import shared_task
from .models import PaymentRequest


logger = logging.getLogger(__name__)


@shared_task
def process_payment_request(payment_request_id: int):
    try:
        payment_request = PaymentRequest.objects.get(id=payment_request_id)
    except PaymentRequest.DoesNotExist:
        logger.error(f"PaymentRequest with id={payment_request_id} does not exist")
        return

    try:
        with transaction.atomic():
            payment_request.status = PaymentRequest.Status.PROCESSING
            payment_request.save(update_fields=["status"])

            time.sleep(10)  # имитация обработки

            payment_request.status = PaymentRequest.Status.COMPLETED
            payment_request.save(update_fields=["status"])
    except Exception as e:
        logger.exception(
            f"Error processing PaymentRequest id={payment_request_id}: {e}"
        )
        payment_request.status = PaymentRequest.Status.FAILED
        payment_request.save(update_fields=["status"])
