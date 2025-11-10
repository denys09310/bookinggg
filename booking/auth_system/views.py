from django.shortcuts import redirect, render
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .form import LoginForm

def register_page(request):
    form = LoginForm()
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("room-list")
    context = {"form": form}
    return render(request, template_name="register.html", context=context)

def login_page(request):
    form = AuthenticationForm()
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("room-list")
    context = {"form": form}
    return render(request, template_name="login.html", context=context)

def logout_page(request):
    if request.user.is_authenticated:
        logout(request)
    return redirect('login')