from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import ProfileUser

def login_profile(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        
        user = authenticate(username = email, password = password)

        if user is not None:

            login(request, user)

            messages.success(request, "Siz tizimga muvaffaqiyatli kirdingiz!")
            return redirect("index")
        else:
            messages.error(request, "Afsuski, bunday akkaunt yo'q!")
            return render(request, "login.html")
    else:
        return render(request, "login.html")


def profile(request):
    return render(request, "profile.html")

def user_logout(request):
    logout(request)

    return redirect("login_profile")


# def signup_profile(request):
#     if request.method == "POST":
#         email = request.POST.get("email")
#         password = request.POST.get("password")

#         User.objects.create(
#             email=email,
#             password=password
#         )
#         messages.success(request, "Akkaunt yaratildi")
#         return render(request, "signup.html")
#     else:
#         return redirect("index")
