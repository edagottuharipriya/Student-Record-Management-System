from django.urls import path
from . import views

urlpatterns = [
    path('', views.fee_list, name='fee_list'),
    path('add/', views.add_fee, name='add_fee'),
]
