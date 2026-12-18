
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('departments/', include('departments.urls')),
    path('employees/', include('employees.urls')),
]
