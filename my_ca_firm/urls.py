from django.contrib import admin
from django.urls import path
from clients.views import dashboard # Add this

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='dashboard'), # This makes it the home page
]