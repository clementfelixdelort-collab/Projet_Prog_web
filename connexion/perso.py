from django import forms
from .models import User

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['photo', 'desc']
        widgets = {
            'desc': forms.Textarea(
                attrs={
                    'rows': 5,
                    'cols': 40,
                }
            ),
        }