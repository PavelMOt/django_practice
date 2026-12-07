
from django.contrib import admin
from django.urls import path
from .views import hello_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', hello_page, name='home'),
]
