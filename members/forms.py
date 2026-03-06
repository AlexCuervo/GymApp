from django import forms
from . import models

class RegisterMember(forms.Form):
    first_name = forms.CharField(label="First Name",max_length=50)
    last_name = forms.CharField(label="Last Name" ,max_length=50)
    member_code = forms.IntegerField(label="Member Code", max_value=99999, required=False)
    phone = forms.IntegerField(label="Phone Number")
    address = forms.CharField(label="Address", widget= forms.Textarea, max_length=400)
    membership = forms.ModelChoiceField(queryset=models.Memberships.objects.all())
    trainer = forms.ModelChoiceField(queryset=models.Staff.objects.all(), required=False, empty_label="No trainer")
    mail = forms.CharField(label="mail", required=False)
    
class RegisterStaff(forms.Form):
    first_name = forms.CharField(label="First Name",max_length=50)
    last_name = forms.CharField(label="Last Name" ,max_length=50)
    phone = forms.IntegerField(label="Phone Number")
    address = forms.CharField(label="Address", widget= forms.Textarea, max_length=400)
    mail = forms.CharField(label="mail", required=False)
    
class CreateMembership(forms.Form):
    name = forms.CharField(label= "Title" , max_length=50)
    duration = forms.IntegerField(label="Duration")
    price = forms.IntegerField(label="Price")
    description = forms.CharField(label="Description", widget=forms.Textarea, max_length=400, required= False)