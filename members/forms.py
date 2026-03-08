from django import forms
from . import models

class RegisterMember(forms.ModelForm):
    class Meta:
        model = models.Members
        fields = [
            "first_name",
            "last_name",
            "member_code",
            "phone",
            "address",
            "membership",
            "trainer",
            "mail",
            "active",
        ]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 3}),
        }
        labels = {
            "first_name": "First Name",
            "last_name": "Last Name",
            "member_code": "Member Code",
            "phone": "Phone Number",
            "address": "Address",
            "membership": "Membership",
            "trainer": "Trainer",
            "mail": "Mail",
            "active": "Active",
        }
    
    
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