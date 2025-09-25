
from django.contrib import admin
from django.urls import path
from core import views as view_core
from foro import views as view_foro

urlpatterns = [
    path('',view_core.home,name="home"),
    path('foro/',view_foro.foro,name="foro"),
    path('admin/', admin.site.urls),
]
