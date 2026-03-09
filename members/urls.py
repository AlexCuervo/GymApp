from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name = 'index'),
    path('members/', views.members_view, name = 'members'),
    path('staff/', views.staff_view, name = 'staff'),
    path('membership/', views.memberships_view, name = 'memberships'),
    path('inventory/', views.inventory_view, name = 'inventory'),
    path('members/<int:id>', views.member_details, name = 'member_details'),
    path('staff/<int:id>', views.staff_details, name = 'staff_details'),
    path('membership/<int:id>', views.membership_details, name = 'membership_details'),
    path('inventory/<int:id>', views.inventory_details, name = 'inventory_details'),
    path('register_member/', views.register_member, name = 'register_member'),
    path('register_staff/', views.register_staff, name = 'register_staff'),
    path('register_membership/', views.register_membership, name = 'register_membership'),
    path('register_item/', views.register_item, name = 'register_item'),
    path('edit_member/<int:id>', views.edit_member, name = 'edit_member'),
    path('edit_staff/<int:id>', views.edit_staff, name = 'edit_staff'),
    path('edit_membership/<int:id>', views.edit_membership, name = 'edit_membership'),
    path('edit_inventory/<int:id>', views.edit_inventory, name = 'edit_inventory'),
]
