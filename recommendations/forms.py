from django import forms

class SoilTestForm(forms.Form):
    crop = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class':'form-control'}))
    nitrogen = forms.IntegerField(required=False, widget=forms.NumberInput(attrs={'class':'form-control', 'placeholder':'ppm'}))
    phosphorus = forms.IntegerField(required=False, widget=forms.NumberInput(attrs={'class':'form-control', 'placeholder':'ppm'}))
    potassium = forms.IntegerField(required=False, widget=forms.NumberInput(attrs={'class':'form-control', 'placeholder':'ppm'}))
    ph = forms.DecimalField(required=False, max_digits=3, decimal_places=1, widget=forms.NumberInput(attrs={'class':'form-control', 'step':'0.1'}))
    moisture = forms.DecimalField(required=False, max_digits=4, decimal_places=2, widget=forms.NumberInput(attrs={'class':'form-control', 'step':'0.01'}))
    location = forms.CharField(required=False, widget=forms.TextInput(attrs={'class':'form-control'}))


# forms.py
from django import forms
from .models import Agriculturist

# forms.py
class AgriculturistForm(forms.ModelForm):
    class Meta:
        model = Agriculturist
        fields = ['name', 'specialization', 'experience', 'contact', 'description', 'photo']  # <-- added photo
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'specialization': forms.TextInput(attrs={'class': 'form-control'}),
            'experience': forms.NumberInput(attrs={'class': 'form-control'}),
            'contact': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows':3}),
        }
