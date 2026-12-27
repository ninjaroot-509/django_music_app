from django.urls import include, re_path
from . import views

app_name = 'music'

urlpatterns = [
    re_path(r'^Albums-R/$', views.index, name='index'),
    re_path(r'^Acceuil/$', views.pageD, name='pageD'),
    re_path(r'^Albums/$', views.albums, name='albums'),
    re_path(r'^Playlistes/$', views.playlist, name='playlist'),
    re_path(r'^Actualites/$', views.post_list, name='blog'),
    re_path(r'^Contact/$', views.contact_us, name='contact'),
    re_path(r'^(?P<year>\d{4})/(?P<month>\d{2})/(?P<day>\d{2})/'r'(?P<post>[-\w]+)/$',views.post_detail,name='post_detail'),
    re_path(r'^Inscrire/$', views.register, name='register'),
    re_path(r'^Connecter/$', views.login_user, name='login_user'),
    re_path(r'^$', views.logout_user, name='logout_user'),
    re_path(r'^404/', views.error_404, name="404"),
    re_path(r'^(?P<album_id>[0-9]+)/$', views.detail, name="detail"),
    re_path(r'^(?P<playlist_id>[0-9]+)/'r'playlistes/$', views.detailp, name="detailp"),
    
    # url(r'^(?P<song_id>[0-9]+)/favorite/$', views.favorite, name='favorite'),
    # url(r'^songs/(?P<filter_by>[a-zA_Z]+)/$', views.songs, name='songs'),
    # url(r'^songs/$', views.songs, name='songs'),
    # url(r'^(?P<album_id>[0-9]+)/favorite_album/$', views.favorite_album, name='favorite_album'),
    
    # url(r'^create_album/$', views.create_album, name='create_album'),
    # url(r'^(?P<album_id>[0-9]+)/create_song/$', views.create_song, name='create_song'),
    # url(r'^(?P<album_id>[0-9]+)/delete_song/(?P<song_id>[0-9]+)/$', views.delete_song, name='delete_song'),
    # url(r'^(?P<album_id>[0-9]+)/delete_album/$', views.delete_album, name='delete_album'),
]

