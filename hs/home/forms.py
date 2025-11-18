from django import forms

from .models import book

class dateinput(forms.DateInput):
    input_type = 'date'

class BookingForm(forms.ModelForm):
    
    class Meta:
        model = book
        fields = '__all__'
        widgets = {
            'date' : dateinput(),
        }
