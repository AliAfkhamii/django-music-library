from django_filters import rest_framework as filters

from music.models import Song


class SongFilter(filters.FilterSet):
    min_duration = filters.NumberFilter(field_name='duration', lookup_expr='gte')

    class Meta:
        model = Song
        fields = []
