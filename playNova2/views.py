from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'playNova2/index.html')

def categoria1(request):
    return render(request, 'playNova2/categoria1.html')

def categoria2(request):
    return render(request, 'playNova2/categoria2.html')

def categoria3(request):
    return render(request, 'playNova2/categoria3.html')

def categoria4(request):
    return render(request, 'playNova2/categoria4.html')

def categoria5(request):
    return render(request, 'playNova2/categoria5.html')

def login(request):
    return render(request, 'playNova2/login.html')

def register(request):
    return render(request, 'playNova2/registro.html')

def modPerfil(request):
    return render(request, 'playNova2/modperfil.html')

def recuperarContrasena(request):
    return render(request, 'playNova2/recuperar.html')