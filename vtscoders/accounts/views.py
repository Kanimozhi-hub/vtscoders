from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# HOME
def home(request):
    return render(request, 'home.html')

def explore(request):
    return render(request, 'explore.html')

def developers(request):
    return render(request, 'developers.html')

def profile(request):
    return render(request, 'profile.html')

def pricing(request):
    return render(request, 'pricing.html')

def messages(request):
    return render(request, 'messages.html')

def joinscale(request):
    return render(request, 'joinscale.html')

def browsescale(request):
    return render(request, 'browsescale.html')

# SIGNUP
def signup_view(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # create user (username = email)
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        # save full name
        user.first_name = fullname
        user.save()

        return redirect('login')

    return render(request, 'signup.html')


# LOGIN
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # login using email as username
        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('home')