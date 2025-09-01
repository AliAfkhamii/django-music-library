from django.urls import path, include
from .views import *

v1_apis = [
    path("artists/", ListCreateArtistAPIView.as_view()),
    path("artists/<int:id>/", RetrieveArtistAPIView.as_view()),

    path("albums/", CreateAlbumAPIView.as_view()),
    path("albums/<int:id>/", RetrieveAlbumAPIView.as_view()),

    path("songs/", ListSongAPIView.as_view()),
    path("songs/", CreateSongAPIView.as_view()),

    path("playlists/", ListPlaylistAPIView.as_view()),

    path("albums/with_song_counts/", ListPlaylistCountAPIView.as_view())
]

urlpatterns = [
    path("v1/", include(v1_apis))
]
