from django.db import models
from django.utils import timezone
# Create your models here.

class Memberships(models.Model):
    name = models.CharField(max_length=200)
    duration = models.PositiveIntegerField()
    price = models.PositiveBigIntegerField()
    description = models.TextField(max_length=400, blank=True, null= True)
    
    register_date = models.DateTimeField(auto_now_add=True)
    last_modify_date = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name


class Staff(models.Model):
    # NAME
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    # photo = models.ImageField()
    
    # CONTACT INFO
    phone = models.PositiveBigIntegerField()
    address = models.TextField(max_length=400)
    mail = models.CharField(max_length=100, blank=True, null=True)
    
    register_date = models.DateTimeField(auto_now_add=True)
    last_modify_date = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.first_name + ' ' + self.last_name


class Members(models.Model):
    
    # NAME
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    member_code = models.PositiveBigIntegerField(unique=True, blank=True, null=True)
    photo = models.ImageField(upload_to="member_photos/", null= True, blank=True)
    
    # CONTACT INFO
    phone = models.PositiveBigIntegerField()
    address = models.TextField(max_length=400)
    mail = models.CharField(max_length=100, blank=True, null=True)
    
    # MEMBERSHIP
    membership = models.ForeignKey(Memberships, on_delete=models.SET_NULL, null=True, blank=True)
    active = models.BooleanField(default=True)
    trainer = models.ForeignKey(Staff, on_delete=models.SET_NULL, blank=True, null=True)
    
    register_date = models.DateTimeField(auto_now_add=True)
    last_modify_date = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if (self.member_code is None) | (self.member_code == ''):
            codes = Members.objects.filter(member_code__isnull=False).exclude(id=self.id).values_list("member_code", flat=True).distinct().order_by("member_code")
            code = 1
            
            for c in codes:
                if code == c: 
                    code +=1
                else: 
                    break
            
            self.member_code = code
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.first_name + ' ' + self.last_name


class Inventory(models.Model):
    item = models.CharField(max_length=100)
    units = models.PositiveIntegerField()
    description = models.TextField(max_length=400, blank=True, null= True)
    
    register_date = models.DateTimeField(auto_now_add=True)
    last_modify_date = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.item