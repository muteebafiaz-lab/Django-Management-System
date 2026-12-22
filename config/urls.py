
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Authentication URLs
    path('', include('accounts.urls')),

    # Existing CRUD URLs
    path('departments/', include('departments.urls')),
    path('employees/', include('employees.urls')),
]
