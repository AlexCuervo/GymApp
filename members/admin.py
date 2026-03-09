from django.contrib import admin
from .import models

# Register your models here.
admin.site.register(models.Members)
admin.site.register(models.Staff)
admin.site.register(models.Memberships)
admin.site.register(models.Inventory)