from django import forms
from .models import Movie

class MovieEntryForm(forms.ModelForm):

    class Meta:
        model = Movie
        fields = ["title", "year", "genre", "image_path", "rating"]

    
    