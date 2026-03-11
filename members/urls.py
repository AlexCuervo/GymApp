from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # home
    path('', views.index, name = 'index'),
    # member
    path('members/', views.members_view, name = 'members'),
    path('members/<int:id>', views.member_details, name = 'member_details'),
    path('register_member/', views.register_member, name = 'register_member'),
    path('edit_member/<int:id>', views.edit_member, name = 'edit_member'),
    path('delete_member/<int:id>', views.delete_member, name = 'delete_member'),
    path('buy_membership/<int:id>', views.buy_membership, name = 'buy_membership'),
    # staff
    path('staff/', views.staff_view, name = 'staff'),
    path('staff/<int:id>', views.staff_details, name = 'staff_details'),
    path('register_staff/', views.register_staff, name = 'register_staff'),
    path('edit_staff/<int:id>', views.edit_staff, name = 'edit_staff'),
    path('delete_staff/<int:id>', views.delete_staff, name = 'delete_staff'),
    # membership
    path('membership/', views.memberships_view, name = 'memberships'),
    path('membership/<int:id>', views.membership_details, name = 'membership_details'),
    path('register_membership/', views.register_membership, name = 'register_membership'),
    path('edit_membership/<int:id>', views.edit_membership, name = 'edit_membership'),
    path('delete_membership/<int:id>', views.delete_membership, name = 'delete_membership'),
    # inventory
    path('inventory/', views.inventory_view, name = 'inventory'),
    path('inventory/<int:id>', views.inventory_details, name = 'inventory_details'),
    path('register_item/', views.register_item, name = 'register_item'),
    path('edit_inventory/<int:id>', views.edit_inventory, name = 'edit_inventory'),
    path('delete_inventory/<int:id>', views.delete_inventory, name = 'delete_inventory'),
    # attendance control 
    path('control/', views.control_view, name = 'control'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
