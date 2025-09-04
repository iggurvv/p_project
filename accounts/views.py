from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm

def register_view(request):
    if request.method == 'POST':
        user_form = UserCreationForm(request.POST)
        if user_form.is_valid():
            user_form.save()
            return redirect('login')
    else:
        user_form = UserCreationForm()
    return render(request, 'register.html', {'user_form': user_form})

def login_view(request):
    if request.method == 'POST':
        usename = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=usename, password=password)
        if user is not None:
            login(request, user)
            return redirect('home_inicio')
        else:
            login_form = AuthenticationForm()
    else:
        login_form = AuthenticationForm()
        return render(request, 'login.html', {'login_form': login_form})
def logout_view(request):
    logout(request)
    return redirect('home_inicio')
          
        
        
    

