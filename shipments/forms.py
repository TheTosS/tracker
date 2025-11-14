from django import forms
from .models import Lieferung

class LieferungForm(forms.ModelForm):
    class Meta:
        model = Lieferung
        fields = ['zeichnungs_nummer', 'menge', 'lieferdatum', 'status', 'notizen']
        widgets = {
            'lieferdatum': forms.DateInput(attrs={'type': 'date'}),
            'notizen': forms.Textarea(attrs={'rows': 3}),
        }
        labels = {
            'zeichnungs_nummer': 'Zeichnungsnummer',
            'menge': 'Anzahl Teile',
            'lieferdatum': 'Versanddatum',
            'status': 'Status',
            'notizen': 'Notizen',
        }