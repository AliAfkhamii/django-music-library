from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Artist(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(null=True, blank=True)


class Album(models.Model):
    title = models.CharField(max_length=100)
    release_date = models.DateField()
    artists = models.ManyToManyField('Artist')
    songs = models.ManyToManyField('Song')


class Song(models.Model):
    title = models.CharField(max_length=100)
    duration = models.FloatField()
    artists = models.ManyToManyField('Artist')


class Playlist(models.Model):
    title = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    songs = models.ManyToManyField('Song')
