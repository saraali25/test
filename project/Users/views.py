from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Profile

# Create your views here.
def index(request):
	context = {}
	return render(request, 'index.html', context)



def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = User.objects.create_user(username=username, password=password)
        Profile.objects.create(user=user)
        return redirect('login')
    return render(request, 'Users/register.html')

def profile(request):
    return render(request, 'Users/profile.html')
