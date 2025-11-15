from django import forms
from .models import Lieferung
from datetime import date

class LieferungForm(forms.ModelForm):
    class Meta:
        model = Lieferung
        fields = ['zeichnungs_nummer', 'menge', 'lieferdatum', 'status', 'notizen']
        widgets = {
            'lieferdatum': forms.DateInput(
                attrs={
                    'type': 'date',
                    'value': date.today().strftime('%Y-%m-%d')  # Aktuelles Datum
                }
            ),
            'notizen': forms.Textarea(attrs={'rows': 3}),
        }
        labels = {
            'zeichnungs_nummer': 'Zeichnungsnummer',
            'menge': 'Anzahl Teile',
            'lieferdatum': 'Versanddatum',
            'status': 'Status',
            'notizen': 'Notizen',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Setze aktuelles Datum als Initialwert, falls nicht bereits gesetzt
        if not self.instance.pk and not self.data.get('lieferdatum'):
            self.initial['lieferdatum'] = date.today()