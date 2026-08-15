from django import forms
from .models import Finalist

class FinalistForm(forms.ModelForm):
    class Meta:
        model = Finalist
        fields = ['name', 'bio', 'photo']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }