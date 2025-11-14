from django.db import models


class Lieferung(models.Model):
    STATUS_CHOICES = [
        ('gesendet', 'Gesendet'),
        ('empfangen', 'Empfangen'),
        ('in_arbeit', 'In Arbeit'),
        ('abgeschlossen', 'Abgeschlossen'),
    ]

    zeichnungs_nummer = models.CharField(max_length=100, verbose_name="Zeichnungsnummer")
    menge = models.IntegerField(verbose_name="Anzahl Teile")
    lieferdatum = models.DateField(verbose_name="Versanddatum")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='gesendet',
        verbose_name="Status"
    )
    erstellt_am = models.DateTimeField(auto_now_add=True, verbose_name="Erstellt am")
    notizen = models.TextField(blank=True, verbose_name="Notizen")

    def __str__(self):
        return f"{self.zeichnungs_nummer} - {self.menge} Stk. - {self.status}"

    class Meta:
        verbose_name = "Lieferung"
        verbose_name_plural = "Lieferungen"