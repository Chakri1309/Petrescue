from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib import messages
from pets.views import (
    admin_requests as pets_admin_requests,
    admin_approve_request as pets_admin_approve_request,
    admin_reject_request as pets_admin_reject_request,
    admin_adoption_requests as pets_admin_adoption_requests,
    admin_approve_adoption as pets_admin_approve_adoption,
    admin_reject_adoption as pets_admin_reject_adoption,
)

def home(request):
    return render(request, 'home.html')

def register_view(request):
    if request.method == "POST":
        email = (request.POST.get('email') or '').strip().lower()
        password1 = request.POST.get('password1') or ''
        password2 = request.POST.get('password2') or ''

        if not email or not password1 or not password2:
            messages.error(request, "All fields are required")
            return redirect('register')

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        User = get_user_model()
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')

        User.objects.create_user(email=email, password=password1)
        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'register.html')

def login_view(request):
    if request.method == "POST":
        email = (request.POST.get('email') or request.POST.get('username') or '').strip().lower()
        password = request.POST.get('password') or ''

        if not email or not password:
            messages.error(request, "Email and password are required")
            return redirect('login')

        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')


def dashboard_redirect(request):
    return redirect('dashboard')


def admin_requests(request):
    return pets_admin_requests(request)


def admin_approve_request(request, pet_id):
    return pets_admin_approve_request(request, pet_id)


def admin_reject_request(request, pet_id):
    return pets_admin_reject_request(request, pet_id)


def admin_adoption_requests(request):
    return pets_admin_adoption_requests(request)


def admin_approve_adoption(request, adoption_id):
    return pets_admin_approve_adoption(request, adoption_id)


def admin_reject_adoption(request, adoption_id):
    return pets_admin_reject_adoption(request, adoption_id)


from .models import Notification
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def notifications(request):

    notifications = Notification.objects.filter(receiver=request.user).order_by('-created_at')
    notifications.filter(is_read=False).update(is_read=True)

    return render(request, "notifications.html", {
        "notifications": notifications
    })
