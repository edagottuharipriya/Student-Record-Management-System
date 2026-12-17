from django.contrib import admin
from django.urls import path, include
from .views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='dashboard'),
    path('students/', include('students.urls')),
    path('attendance/', include('attendance.urls')),
    path('fees/', include('fees.urls')),
]
