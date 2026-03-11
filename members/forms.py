from django import forms
from . import models
from datetime import date
from dateutil.relativedelta import relativedelta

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
            "mail",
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
            "mail": "Mail",
        }


class BuyMembership(forms.ModelForm):
    class Meta:
        model = models.Members
        fields = [
            "membership",
            "trainer",
        ]
        labels = {
            "membership":"Membership",
            "trainer":"Trainer",
        }
        
    def save(self, commit=True):
        member = super().save(commit=False)
        
        member.active = True
        member.active_date = date.today()
        
        member.end_active_date = member.active_date + relativedelta(years=member.membership.years, months=member.membership.months,days=member.membership.days)
        print()

        if commit:
            member.save()
        return member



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
        


class CreateMembership(forms.ModelForm):
    class Meta:
        model = models.Memberships
        fields = [
            "name",
            "years",
            "months",
            "days",
            "price",
            "description",
            "trainer",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3})
        }
        labels = {
            "name": "Title",
            "years": "Years",
            "months": "Months",
            "days": "Days",
            "price": "Price",
            "description": "Description",
            "Trainer": "Trainer",
        }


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