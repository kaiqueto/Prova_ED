from django.shortcuts import render
from portal.forms import ProfessorForm
# GET, POST, PUT, DELETE
# REQUEST <-> RESPONSE
# RENDER -> RENDERIZAR

# CRIANDO UMA VIEW PARA APRESENTAR A PÁGINA INDEX - USE FUNÇÃO
def index(request):  # É a request feita pelo usuário
    return render(
        request,
        'portal/index.html'
    )

def cadastro(request):
    form = ProfessorForm()
    return render(request, 'portal/cadastro.html', {'form': form})
#Conferir depois