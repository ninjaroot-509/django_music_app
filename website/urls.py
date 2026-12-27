from django.urls import include, re_path
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static


from . import views

urlpatterns = [
    re_path(r'^DOCTYPE_CODERS/ADM/', admin.site.urls),
    re_path(r'^', include('music.urls')),
    re_path(r'^$', views.page),
]

admin.site.site_header = "Administration de DOCTYPE_Coders"
admin.site.site_title = "DOCTYPE_CODERS"
admin.site.index_title = "Bienvenue Admin"

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
