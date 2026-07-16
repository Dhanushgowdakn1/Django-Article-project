from django.urls import path
from . import views

urlpatterns = [
    path('item/',views.item_create_read),
    path('item/<int:pk>/',views.item_update_delete)
]
