def lista(request):
    return render(request, 'produtos/lista.html')
from django.shortcuts import render

def home_view(request):
    return render(request, 'home.html')
