from django.shortcuts import render
from django.http import *
from utils.validators import email_validation, password_validation,fullname_validation
from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .models import User, Role
def home(request: HttpRequest):
    if request.COOKIES.get('email') is None:
        return redirect('login')
    
    return render(request, 'home.html')
def header(request:HttpRequest):
    return render(request, 'header.html')
# def show_login_page(request: HttpRequest):
#     if request.method == "GET":
#         if request.COOKIES.get('email') is not None:
#             return redirect('')
#         return render(request, 'login.html')
#     return login(request)

def show_login(request: HttpRequest):
    if request.method == "GET":
        if request.COOKIES.get('email') is not None:
            return redirect('home')
        else:
           return render(request, 'login.html')
    return login(request)
def show_signup(request: HttpRequest):
    if request.method == "GET":
        if request.COOKIES.get('email') is not None:
            return redirect('home')
        
        return render(request, 'signup.html')
    return signup(request)
        
def login(request: HttpRequest):
    email = request.POST.get('email')
    password = request.POST.get('password')

    if request.method == "GET":
        return render(request, 'login.html', {"success": None, "error": None})
    if email is None or password is None:
       return render(request, 'login.html', {
           "error": "Email and password are compulsory"
       })
   
    user = User.objects.filter(email=email).first()
    if user is None:
        return render(request, 'login.html', {
           "error": "Wrong email or password"
       })
    
    is_password_valid = check_password(password, user.password_hash)
    if not is_password_valid:
        return render(request, 'login.html', {
           "error": "Wrong email or password"
       })
    response = redirect("home")
    response.set_cookie(
        key='email',
        value=email,
    )
    
    return response



 
def signup(request: HttpRequest):
    email = request.POST.get('email')
    password = request.POST.get('password')
    fullname=request.POST.get('fullname')
    confirm_password=request.POST.get('confirm')
    if request.method == "GET":
        return render(request, 'signup.html', {"success": None, "error": None})
    
    if fullname is None or email is None or password is None :
        return render(request, 'signup.html', {
            "error": "Email and password are compulsory"
        })

    is_email_valid = email_validation.validate(email)
    if not is_email_valid:
        return render(request, 'signup.html', {
            "error": "Invalid email"
        })



    is_password_valid = password_validation.validate(password)
    if not is_password_valid:
        return render(request, 'signup.html', {
            "error": "Password must contain at least 8 characters, 1 capital, 1 small, 1 number, and 1 special char"
        })
    if password!=confirm_password:
        return render(request, 'signup.html', {
            "error": "Password not match"
        })


    existing_user = User.objects.filter(email=email)
    if existing_user.count() > 0:
        return render(request, 'signup.html', {
            "error": "Sorry, this email is not available"
        })

    customer_role, created = Role.objects.get_or_create(name="Customer")

    user = User()
    user.email = email
    user.name=fullname
    user.password_hash = make_password(password)
    user.role = customer_role
    user.save()

    response = redirect('login')
    return response


# def home(request:HttpRequest):
#     return render(request, 'home.html')

def logout(request: HttpRequest):
    response = redirect('/user/login')
    response.delete_cookie('email')
    
    return response