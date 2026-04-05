from django import forms

from .models import VolleyPlayer


class VolleyPlayerForm(forms.ModelForm):
    date_joined = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"})
    )

    class Meta:
        model = VolleyPlayer
        fields = [
            "name",
            "date_joined",
            "position",
            "salary_payment",
            "contact_person",
        ]
