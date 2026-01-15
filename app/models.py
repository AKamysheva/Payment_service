from django.db import models


class PaymentRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PROCESSING = "processing", "Processing"
        COMPLETED = "completed", "Completed"
        FAILED = "failed", "Failed"

    class Currency(models.TextChoices):
        USD = "USD", "US Dollar"
        EUR = "EUR", "Euro"
        RUB = "RUB", "Russian Ruble"

    amount = models.PositiveIntegerField(verbose_name="Cумма выплаты")
    currency = models.CharField(
        max_length=3, choices=Currency, default=Currency.RUB, verbose_name="Валюта"
    )
    recipient_details = models.CharField(
        max_length=500, verbose_name="Реквизиты получателя"
    )
    status = models.CharField(
        max_length=20,
        choices=Status,
        default=Status.PENDING,
        verbose_name="Статус заявки",
    )
    description = models.description = models.TextField(
        blank=True, null=True, verbose_name="Комментарий"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    def __str__(self) -> str:
        return f"PaymentRequest {self.id} - {self.amount} {self.currency}"

    class Meta:
        verbose_name = "Заявка на выплату"
        verbose_name_plural = "Заявки на выплату"
        ordering = ["-created_at"]
