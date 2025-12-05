from rest_framework import serializers
from .models import Show, Favorite, Actor, Genre


# ==========================
# Genre Serializer
# ==========================
class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genreId', 'genreType']


# ==========================
# Actor Serializer
# ==========================
class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actorId', 'actorName']


# ==========================
# MAIN SHOW SERIALIZER
# ==========================
class ShowSerializer(serializers.ModelSerializer):
    genres = GenreSerializer(many=True)     # nested genres
    actors = ActorSerializer(many=True)     # nested actors

    class Meta:
        model = Show
        fields = [
            'showId',
            'showTitle',
            'showDescription',
            'showType',
            'imageUrl',
            'releaseDate',
            'genres',
            'actors'
        ]


# ==========================
# Favorite Serializer
# ==========================
class FavoriteSerializer(serializers.ModelSerializer):
    show = ShowSerializer()   # full nested show details

    class Meta:
        model = Favorite
        fields = ['id', 'show']
