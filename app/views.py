from django.http import JsonResponse
from rest_framework import viewsets
from .models import PaymentRequest
from .serializers import PaymentRequestSerializer
from .tasks import process_payment_request


def api_root(request):
    return JsonResponse(
        {
            "project": "Service for managing payment requests",
            "endpoints": {
                "список заявок": "/api/payouts/",
                "получение заявки по идентификатору": "/api/payouts/{id}/",
                "создание новой заявки": "/api/payouts/",
                "частичное обновление заявки ": "/api/payouts/{id}/",
                "удаление заявки": "/api/payouts/{id}/",
            },
        }
    )


class PaymentRequestViewSet(viewsets.ModelViewSet):
    queryset = PaymentRequest.objects.all()
    serializer_class = PaymentRequestSerializer

    def perform_create(self, serializer):
        payment_request = serializer.save()
        process_payment_request.delay(payment_request.id)
