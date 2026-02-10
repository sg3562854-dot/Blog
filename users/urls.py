from django.urls import path, include

from .views import login_profile, user_logout, profile

urlpatterns = [
    path('login/', login_profile, name='login_profile'),
    path('logout/', user_logout, name='user_logout'),
    path('profile/', profile, name='profile'),
]