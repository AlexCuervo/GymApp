from django.shortcuts import render, redirect, get_object_or_404
from . import models, forms
from datetime import date
# Create your views here.

# HOMEPAGE
def index(request):
    return render(request, 'index.html')


# MEMBERS
def members_view(request):
    members = models.Members.objects.all()
    return render(request, 'member/member.html', {'members': members})

def member_details(request, id):
    member = get_object_or_404(models.Members, id=id)
    return render(request, 'member/member_details.html', {'member': member})

def register_member(request):
    if request.method == "POST":
        form = forms.RegisterMember(request.POST, request.FILES)
        if form.is_valid():
            new_member = form.save(commit=True)
            return redirect("member_details", new_member.pk)
        else:
            return render(request, "member/register_member.html", {"form": form})
    else:
        form = forms.RegisterMember()
        return render(request, "member/register_member.html", {"form": form})

def edit_member(request, id):
    member = get_object_or_404(models.Members, id=id)
    
    if request.method == "POST":
        form = forms.RegisterMember(request.POST, request.FILES, instance=member)
        if form.is_valid():
            form.save()
            return redirect("member_details", member.pk)
        else:
            return render(request, "member/edit_member.html", {"form":form, "member":member})
    else:
        form = forms.RegisterMember(instance=member)
        return render(request, "member/edit_member.html", {"form":form, "member":member})

def delete_member(request, id):
    item = models.Members.objects.filter(id=id).delete()
    return redirect('members')

def buy_membership(request, id):
    member = get_object_or_404(models.Members, id=id)
    
    if request.method == "POST":
        form = forms.BuyMembership(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect("member_details", member.pk)
        else:
            return render(request, "member/edit_member.html", {"form":form, "member":member})
    else:
        form = forms.BuyMembership(instance=member)
        return render(request, "member/edit_member.html", {"form":form, "member":member})


# STAFF
def staff_view(request):
    staff = models.Staff.objects.all()
    return render(request, 'staff/staff.html', {'staff': staff})

def staff_details(request, id):
    employee = get_object_or_404(models.Staff, id=id)
    return render(request, 'staff/staff_details.html', {'employee': employee})

def register_staff(request):
    if request.method == "POST":
        form = forms.RegisterStaff(request.POST)
        if form.is_valid():
            new_staff = form.save(commit=True)
            return redirect("staff_details", new_staff.pk)
        else:
            return render(request, "staff/register_staff.html", {"form": form})
    else:
        form = forms.RegisterStaff()
        return render(request, "staff/register_staff.html", {"form": form})

def edit_staff(request, id):
    employee = get_object_or_404(models.Staff, id=id)
    
    if request.method == "POST":
        form = forms.RegisterStaff(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect("staff_details", employee.pk)
        else: 
            return render(request, "staff/edit_staff.html", {"form":form, "employee":employee})
    else:
        form = forms.RegisterStaff(instance=employee)
        return render(request, "staff/edit_staff.html", {"form":form, "employee":employee})

def delete_staff(request, id):
    models.Staff.objects.filter(id=id).delete()
    return redirect('staff')


# MEMBERSHIP
def memberships_view(request):
    memberships = models.Memberships.objects.all()
    return render(request, 'membership/membership.html', {'memberships': memberships})

def membership_details(request, id):
    membership = get_object_or_404(models.Memberships, id=id)
    return render(request, 'membership/membership_details.html', {'membership': membership})

def register_membership(request):
    if request.method == "POST":
        form = forms.CreateMembership(request.POST)
        if form.is_valid():
            new_membership = form.save(commit=True)
            return redirect("membership_details", new_membership.pk)
        else:
            return render(request, "membership/register_membership.html", {"form": form})
    else:
        form = forms.CreateMembership()
        return render(request, "membership/register_membership.html", {"form": form})

def edit_membership(request, id):
    membership = get_object_or_404(models.Memberships, id=id)
    
    if request.method == "POST":
        form = forms.CreateMembership(request.POST, instance=membership)
        if form.is_valid():
            form.save()
            return redirect("membership_details", membership.pk)
        else:
            return render(request, "membership/edit_membership.html", {"form":form, "membership":membership})
    else:
        form = forms.CreateMembership(instance=membership)
        return render(request, "membership/edit_membership.html", {"form":form, "membership":membership})

def delete_membership(request, id):
    models.Memberships.objects.filter(id=id).delete()
    return redirect('memberships')


# INVENTORY
def inventory_view(request):
    inventory = models.Inventory.objects.all()
    return render(request, 'inventory/inventory.html', {'inventory': inventory})

def inventory_details(request, id):
    item = get_object_or_404(models.Inventory, id=id)
    return render(request, 'inventory/inventory_details.html', {'item': item})

def register_item(request):
    if request.method == "POST":
        form = forms.RegisterItem(request.POST)
        if form.is_valid():
            new_item = form.save(commit=True)
            return redirect("inventory_details", new_item.pk)
        else:
            return render(request, "inventory/register_item.html", {"form": form})
    else:
        form = forms.RegisterItem()
        return render(request, "inventory/register_item.html", {"form": form})

def edit_inventory(request, id):
    item = get_object_or_404(models.Inventory, id=id)
    
    if request.method == "POST":
        form = forms.RegisterItem(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect("inventory_details", item.pk)
        else:return render(request, "inventory/edit_inventory.html", {"form":form, "item":item})
    else:
        form = forms.RegisterItem(instance=item)
        return render(request, "inventory/edit_inventory.html", {"form":form, "item":item})

def delete_inventory(request, id):
    models.Inventory.objects.filter(id=id).delete()
    return redirect('inventory')

def control_view(request):
    return render(request, 'attendance_control/control.html')

