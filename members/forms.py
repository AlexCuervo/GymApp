from django import forms
from . import models


class RegisterMember(forms.ModelForm):
    class Meta:
        model = models.Members
        fields = [
            "first_name",
            "last_name",
            "photo",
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
            "photo": "Photo",
            "member_code": "Member Code",
            "phone": "Phone Number",
            "address": "Address",
            "membership": "Membership",
            "trainer": "Trainer",
            "mail": "Mail",
            "active": "Active",
        }


class RegisterStaff(forms.ModelForm):
    class Meta:
        model = models.Staff
        fields = [
            "first_name",
            "last_name",
            "phone",
            "address",
            "mail",
        ]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 3})
        }
        labels = {
            "first_name": "First Name",
            "last_name": "Last Name",
            "phone": "Phone Number",
            "address": "Address",
            "mail": "Mail",
        }

    # first_name = forms.CharField(label="First Name",max_length=50)
    # last_name = forms.CharField(label="Last Name" ,max_length=50)
    # phone = forms.IntegerField(label="Phone Number")
    # address = forms.CharField(label="Address", widget= forms.Textarea, max_length=400)
    # mail = forms.CharField(label="mail", required=False)


class CreateMembership(forms.ModelForm):
    class Meta:
        model = models.Memberships
        fields = [
            "name",
            "duration",
            "price",
            "description",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3})
        }
        labels = {
            "name": "Title",
            "duration": "Duration",
            "price": "Price",
            "description": "Description",
        }
    # name = forms.CharField(label= "Title" , max_length=50)
    # duration = forms.IntegerField(label="Duration")
    # price = forms.IntegerField(label="Price")
    # description = forms.CharField(label="Description", widget=forms.Textarea, max_length=400, required= False)

class RegisterItem(forms.ModelForm):
    class Meta:
        model = models.Inventory
        fields = [
            "item",
            "units",
            "description",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3})
        }
        labels = {
            "item":"Item",
            "units":"Units",
            "description":"Description",
        }