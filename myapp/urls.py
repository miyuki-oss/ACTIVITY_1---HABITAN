# myapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.guestbook, name="guestbook"),
    path("test-sms/", views.test_sms_view, name="test_sms"),
    # Keep your other app paths here if they exist in views.py, e.g.:
    # path("inventory/", views.inventory_list, name="inventory_list"),
]
