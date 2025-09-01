from django.db.models.aggregates import Count
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status
from rest_framework.generics import ListCreateAPIView, RetrieveAPIView, CreateAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .filters import SongFilter
from .models import Artist
from .serializers import *


class ListCreateArtistAPIView(APIView):
    http_method_names = ['get', 'post']

    def get(self, request):
        if not request.user.is_authenticated:
            return Response({"message": "Not Authenticated"}, status=status.HTTP_401_UNAUTHORIZED)

        artists = Artist.objects.all()
        serializer = ListArtistSerializer(artists, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = CreateArtistSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ListCreateArtistGenericAPIView(ListCreateAPIView):
    queryset = Artist.objects.all()

    def get_permissions(self):
        if self.request.method.lower() == "post":
            self.permission_classes.append(IsAuthenticated)
        return super().get_permissions()

    def get_serializer_class(self):
        if self.request.method.lower() == "post":
            return CreateArtistSerializer
        if self.request.method.lower() == "get":
            return ListArtistSerializer


class RetrieveArtistAPIView(APIView):

    def get(self, request, pk):
        artist = Artist.objects.filter(id=pk).first()

        if not artist:
            return Response({"message": "Artist Not Found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = RetrieveArtistSerializer(artist)

        return Response(serializer.data, status=status.HTTP_200_OK)


class RetrieveArtistGenericAPIView(RetrieveAPIView):
    queryset = Artist.objects.all()
    lookup_field = 'id'
    lookup_url_kwarg = 'id'
    serializer_class = RetrieveArtistSerializer


class CreateAlbumAPIView(APIView):

    def post(self, request):
        if not request.user.is_authenticated:
            return Response({"message": "Not Authenticated"}, status=status.HTTP_401_UNAUTHORIZED)

        serializer = CreateAlbumSerializer(request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(artist=request.user.id)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CreateAlbumGenericAPIView(CreateAPIView):
    queryset = Album.objects.all()
    serializer_class = CreateAlbumSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(artist=self.request.user.id)


class RetrieveAlbumAPIView(APIView):

    def get(self, request, pk):
        album = Album.objects.filter(pk=pk).first()

        if not album:
            return Response({"message": "Album Not Found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = RetrieveAlbumSerializer(album)

        return Response(serializer.data, status=status.HTTP_200_OK)


class RetrieveAlbumGenericAPIView(RetrieveAPIView):
    queryset = Album.objects.all()
    serializer_class = RetrieveAlbumSerializer
    lookup_field = "id"
    lookup_url_kwarg = "id"


class ListSongAPIView(APIView):

    def get(self, request):
        songs = Song.objects.filter(**request.params)
        filtered_queryset = SongFilter(request.query_params, queryset=songs)
        serializer = ListSongSerializer(filtered_queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ListSongGenericAPIView(ListAPIView):
    queryset = Song.objects.all()
    serializer = ListSongSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = SongFilter


class CreateSongAPIView(APIView):

    def post(self, request):
        if not request.user.is_authenticated():
            return Response({"message": "Not Authenticated"}, status=status.HTTP_401_UNAUTHORIZED)

        serializer = CreateSongSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CreateSongGenericAPIView(CreateAPIView):
    queryset = Song.objects.all()
    serializer_class = CreateSongSerializer
    permission_classes = [IsAuthenticated]


class ListPlaylistAPIView(APIView):

    def get(self, request):
        if not request.user.is_authenticated():
            return Response({"message": "Not Authenticated"}, status=status.HTTP_401_UNAUTHORIZED)

        playlist = Playlist.objects.filter(user=request.user)
        serializer = ListPlaylistSerializer(playlist, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ListPlaylistGenericAPIView(ListAPIView):
    serializer_class = ListPlaylistSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Playlist.objects.filter(user=self.request.user)


class CreatePlaylistAPIView(APIView):

    def post(self, request):
        serializer = CreatePlaylistSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        playlist_obj = serializer.save()

        data = ListPlaylistSerializer(playlist_obj).data
        return Response(data, status.HTTP_201_CREATED)


class CreatePlaylistGenericAPIView(CreateAPIView):
    serializer_class = CreatePlaylistSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        playlist_obj = serializer.save()

        data = ListPlaylistSerializer(playlist_obj).data
        return Response(data, status=status.HTTP_201_CREATED)


class ListPlaylistCountAPIView(APIView):

    def get(self, request):
        queryset = Playlist.objects.filter(user=request.user).annotate(song_counts=Count('songs'))
        serializer = ListPlaylistCountSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
