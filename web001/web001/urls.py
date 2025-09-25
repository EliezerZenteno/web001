from django.contrib import admin
from django.urls import path
from core import views as view_core
from foro import views as view_foro
from django.conf import settings

urlpatterns = [
    path('',view_core.home,name="home"),
    path('foro/',view_foro.foro,name="foro"),
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_UR ,
                          document_root=settings.MEDIA_ROOT)
    
