from django.shortcuts import render, redirect, get_object_or_404
from . import models, forms

# Create your views here.


def index(request):
    return render(request, 'index.html')


def members_view(request):
    members = models.Members.objects.all()
    return render(request, 'member/member.html', {'members': members})


def staff_view(request):
    staff = models.Staff.objects.all()
    return render(request, 'staff/staff.html', {'staff': staff})


def memberships_view(request):
    memberships = models.Memberships.objects.all()
    return render(request, 'membership/membership.html', {'memberships': memberships})


def member_details(request, id):
    member = get_object_or_404(models.Members, id=id)
    return render(request, 'member/member_details.html', {'member': member})


def staff_details(request, id):
    employee = get_object_or_404(models.Staff, id=id)
    return render(request, 'staff/staff_details.html', {'employee': employee})


def membership_details(request, id):
    membership = get_object_or_404(models.Memberships, id=id)
    return render(request, 'membership/membership_details.html', {'membership': membership})


def register_member(request):
    if request.method == "GET":
        return render(request, "member/register_member.html", {'form': forms.RegisterMember()})
    else:
        new_member = models.Members.objects.create(first_name=request.POST['first_name'], last_name= request.POST['last_name'], member_code=request.POST['member_code'], phone= request.POST['phone'], address= request.POST['address'], membership_id = request.POST['membership'], trainer_id = request.POST['trainer'], mail= request.POST['mail'], active = True)
        return redirect('member_details', new_member.pk)

def register_staff(request):
    if request.method == "GET":
        return render(request, "staff/register_staff.html", {'form': forms.RegisterStaff()})
    else:
        models.Staff.objects.create(first_name= request.POST['first_name'], last_name= request.POST['last_name'], phone= request.POST['phone'], address =request.POST['address'], mail= request.POST['mail'])
        return redirect('staff')

def register_membership(request):
    if request.method == "GET":
        return render(request, "membership/register_membership.html", {'form': forms.CreateMembership()})
    else:
        models.Memberships.objects.create(name= request.POST['name'], duration= request.POST['duration'], price= request.POST['price'], description= request.POST['description'])
        return redirect('memberships')
