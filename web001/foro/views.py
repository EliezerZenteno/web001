from django.shortcuts import render
from .models import Noticia

def foro(request):
    noticia=Noticia.objects.all()
    return render(request,"foro/noticia.html",
                  {'noticia':noticia})
