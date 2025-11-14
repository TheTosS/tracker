from django.db import models


class Shipment(models.Model):
    # Статусы для выпадающего списка
    STATUS_CHOICES = [
        ('sent', 'Отправлено'),
        ('received', 'Получено'),
        ('in_progress', 'В работе'),
        ('completed', 'Завершено'),
    ]

    drawing_number = models.CharField(max_length=100, verbose_name="Номер чертежа")
    quantity = models.IntegerField(verbose_name="Количество деталей")
    shipment_date = models.DateField(verbose_name="Дата отправки")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='sent',
        verbose_name="Статус"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    notes = models.TextField(blank=True, verbose_name="Примечания")

    def __str__(self):
        return f"{self.drawing_number} - {self.quantity} шт. - {self.status}"

    class Meta:
        verbose_name = "Отгрузка"
        verbose_name_plural = "Отгрузки"