from django.contrib import admin
from django.urls import path, include
from common.views import index

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', index, name='index'),
    path("maqola/", include("common.urls")),
    path("user/", include("users.urls"))
]