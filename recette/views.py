from django.shortcuts import render
from.models import recette



# Create your views here.
def index(request):
    context={'donnees':recette.objects.all()}
    return render(request,'liste.html', context)


def show(request,id):
    context={'donnee':recette.objects.get(pk=id)}
    return render(request,'detail.html', context)
