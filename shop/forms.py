from django import forms
from .models import Partner


class PartnerForm(forms.ModelForm):
    rating = forms.IntegerField(label="Рейтинг", min_value=0)
    email = forms.EmailField(label="Электронная почта")

    class Meta:
        model = Partner
        fields = [
            "partner_type", "name", "director", "phone",
            "email", "address", "inn", "rating"
        ]
        labels = {
            "partner_type": "Тип партнёра",
            "name": "Название компании",
            "director": "ФИО директора",
            "phone": "Телефон",
            "address": "Юридический адрес",
            "inn": "ИНН",
        }
        widgets = {
            "name": forms.TextInput(),
            "director": forms.TextInput(),
            "phone": forms.TextInput(),
            "address": forms.TextInput(),
            "inn": forms.TextInput(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["partner_type"].label_from_instance = lambda obj: obj.name