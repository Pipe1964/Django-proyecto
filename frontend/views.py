from django.shortcuts import render

def home(request):
    return render(request,'frontend/home.html')

def contacto(request):
    return render(request, 'contacto.html')



# Create your views here.
