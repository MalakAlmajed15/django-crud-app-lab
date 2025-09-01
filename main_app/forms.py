from django import forms
from .models import Movie, Director

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['name', 'release_date', 'language', 'director']

class DirectorForm(forms.ModelForm):
    class Meta:
        model = Director
        fields = ['first_name', 'last_name']