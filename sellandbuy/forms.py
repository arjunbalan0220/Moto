from django import forms
from .models import SellandBuy

class BikeForm(forms.ModelForm):
    class Meta:
        model = SellandBuy
        fields = '__all__'
        labels={
            'name':"Owner Name",
            'email':"Email",
            'phone':"Phone Number",
            'bikemodel':"Bike Model",
            'year':"Year of Manufacture",
            'price':"Price",
            'description':"Description",
            'image':"image"
        }
        
        
        
    
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if "@" not in email:
            raise forms.ValidationError("Enter a valid email address.")
        return email