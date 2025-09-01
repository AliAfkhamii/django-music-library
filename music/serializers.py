from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from music.models import Artist, Album, Song, Playlist


class ListArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = '__all__'


class CreateArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = "__all__"
        read_only_fields = ["id"]


class AlbumSerializer(serializers.ModelSerializer):
    class Meta:
        model = Album
        fields = ["id", "title", "release_date"]


class RetrieveArtistSerializer(serializers.ModelSerializer):
    albums = serializers.SerializerMethodField()

    class Meta:
        model = Artist
        fields = [
            "id",
            "name",
            "bio",
            "albums"
        ]

    def get_albums(self, obj):
        albums = Album.objects.filter(artists=obj)
        return AlbumSerializer(albums, many=True).data


class CreateAlbumSerializer(serializers.ModelSerializer):
    artist = PrimaryKeyRelatedField(queryset=Artist.objects.all())

    class Meta:
        model = Album
        fields = [
            "id",
            "title",
            "release_date",
            "artist"
        ]
        read_only_fields = ["id"]


class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = ["id", "name"]


class SongSerializer(serializers.ModelSerializer):
    class Meta:
        model = Song
        exclude = ["artists"]


class RetrieveAlbumSerializer(serializers.ModelSerializer):
    artists = ArtistSerializer(many=True)
    songs = SongSerializer(many=True)

    class Meta:
        model = Album
        fields = "__all__"


class SongAlbumSerializer(serializers.ModelSerializer):
    class Meta:
        model = Album
        fields = ["id", "title"]


class ListSongSerializer(serializers.ModelSerializer):
    albums = serializers.SerializerMethodField(many=True)

    class Meta:
        model = Song
        fields = "__all__"

    def get_albums(self, obj):
        albums = Album.objects.filter(songs__in=obj)
        serializer = SongAlbumSerializer(albums, many=True)
        return serializer.data


class CreateSongSerializer(serializers.ModelSerializer):
    artists = serializers.PrimaryKeyRelatedField(queryset=Artist.objects.all(), many=True)
    albums = serializers.SerializerMethodField(many=True)

    class Meta:
        model = Song
        fields = ["id", "title", "duration", "artists"]
        read_only_fields = ["id"]

    def get_albums(self, obj):
        albums = Album.objects.filter(songs=obj)
        serializer = SongAlbumSerializer(albums, many=True)
        return serializer.data


class PlaylistSongSerializer(serializers.ModelSerializer):
    class Meta:
        model = Album
        fields = ["id", "title"]


class ListPlaylistSerializer(serializers.ModelSerializer):
    songs = PlaylistSongSerializer(read_only=True, many=True)

    class Meta:
        model = Playlist
        fields = [
            "id", "title", "songs"
        ]


class CreatePlaylistSerializer(serializers.ModelSerializer):
    title = serializers.CharField(write_only=True)
    songs = serializers.PrimaryKeyRelatedField(many=True, write_only=True)

    class Meta:
        model = Playlist
        fields = ["title", "songs"]


class ListPlaylistCountSerializer(serializers.ModelSerializer):
    song_counts = serializers.IntegerField()

    class Meta:
        model = Playlist
        fields = ["id", "title", "song_counts"]
