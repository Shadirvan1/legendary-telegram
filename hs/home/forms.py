from django import forms

from .models import book,contact_user,reister_model


class dateinput(forms.DateInput):
    input_type = 'date'

class BookingForm(forms.ModelForm):
    
    class Meta:
        model = book
        fields = '__all__'
        widgets = {
            'date' : dateinput(),
        }

class contactform(forms.ModelForm):
    class Meta:
        model = contact_user
        fields = ['name' , 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder':"enter your name"}),
            'message': forms.Textarea(attrs={'placeholder':"enter your messages"})
        }
        
        

       
class registerform(forms.ModelForm):
    class Meta:
        model = reister_model
        fields = '__all__'
        