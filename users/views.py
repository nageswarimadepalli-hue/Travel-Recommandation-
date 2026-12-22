from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.models import UserProfile


def register_view(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome aboard, {user.username}! Your travel advisor account is ready.")
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect(request.GET.get('next', 'home'))
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    """User logout view"""
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('home')


@login_required
def profile_view(request):
    """User profile and preferences view"""
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        profile.home_country = request.POST.get('home_country', profile.home_country)
        profile.home_city = request.POST.get('home_city', profile.home_city)
        profile.preferred_currency = request.POST.get('preferred_currency', profile.preferred_currency)
        profile.preferred_travel_style = request.POST.get('preferred_travel_style', profile.preferred_travel_style)
        profile.bio = request.POST.get('bio', profile.bio)
        profile.save()
        messages.success(request, "Your travel profile preferences have been updated!")
        return redirect('users:profile')

    context = {
        'profile': profile,
    }
    return render(request, 'users/profile.html', context)
