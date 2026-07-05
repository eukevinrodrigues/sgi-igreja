from django import forms
from .models import ConfiguracaoIgreja, Evento, Membro

class DateInput(forms.DateInput):
    input_type = "date"

class MembroForm(forms.ModelForm):
    class Meta:
        model = Membro
        fields = "__all__"
        widgets = {
            "nascimento": DateInput(), "data_casamento": DateInput(),
            "data_recebimento": DateInput(), "data_consagracao": DateInput(),
            "batismo_data": DateInput(), "data_batismo_espirito": DateInput(),
            "observacoes": forms.Textarea(attrs={"rows": 4}),
        }

class ConfiguracaoIgrejaForm(forms.ModelForm):
    class Meta:
        model = ConfiguracaoIgreja
        fields = "__all__"

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = "__all__"
        widgets = {"data": DateInput()}
