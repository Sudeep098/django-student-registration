from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import Student

# Create your views here.
def home(request):
    return render(request,'index.html')

def register(request):
    if request.method == 'POST':
        full_name = request.POST.get('name')
        email = request.POST.get('email')
        if full_name and email:
            Student.objects.create(full_name=full_name, email=email)
            return redirect('home')
        # Re-render form on error
        return render(request, 'register.html')
    return render(request, 'register.html')
