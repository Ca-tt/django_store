from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from typing import Optional


def profile(request: HttpRequest) -> HttpResponse:
    return render(request, "store/account/profile.html")


#? pages
# def login(request: HttpRequest) -> HttpResponse:
#     return render(request, "users/login.html")

# def reset_password(request: HttpRequest) -> HttpResponse:
#     return render(request, "users/reset-password.html")