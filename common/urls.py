from django.contrib import admin
from django.urls import path, include

from .views import detail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('detail/<int:id>', detail , name='detail')
]