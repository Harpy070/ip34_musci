from django import forms
from .models import Genre

class GenreForm(forms.ModelForm):
    class Meta:
        model=Genre
        fields=['title', 'eng_title', 'description']
        labels= {
            'title': 'Название на русском',
            'eng_title': 'Название на английском',
            'description': 'Описание',
        }