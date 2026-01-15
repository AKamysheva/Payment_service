from unittest.mock import patch
from django.urls import reverse
from rest_framework.test import APITestCase
from .models import PaymentRequest


# Create your tests here.
class PaymentRequestAPITest(APITestCase):
    def test_create_payment_request_success(self):
        url = reverse("payout-list")
        data = {
            "amount": 1000,
            "currency": "USD",
            "recipient_details": "4567896373733",
            "description": "Test payout",
        }
        response = self.client.post(
            url, data, format="json"
        )  # Отправляем POST-запрос с данными в формате JSON

        self.assertEqual(response.status_code, 201)
        self.assertEqual(PaymentRequest.objects.count(), 1)

        pr = PaymentRequest.objects.first()
        self.assertEqual(pr.amount, 1000)
        self.assertEqual(pr.currency, "USD")
        self.assertEqual(pr.recipient_details, "4567896373733")
        self.assertEqual(pr.description, "Test payout")

    @patch("app.views.process_payment_request.delay")
    def test_celery_task_called_on_create(self, mock_celery_delay):
        url = reverse("payout-list")
        data = {"amount": 500, "currency": "EUR", "recipient_details": "566763569999"}
        response = self.client.post(url, data, format="json")

        self.assertEqual(response.status_code, 201)

        pr_id = response.data["id"]

        mock_celery_delay.assert_called_once_with(pr_id)
