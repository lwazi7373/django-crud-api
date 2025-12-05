from django.db import models
from accounts.models import CustomUser
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

# ==========================
# GENRES
# ==========================
class Genre(models.Model):
    genreId = models.AutoField(primary_key=True)
    genreType = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = 'genre' # name to be used for the table
        verbose_name = 'Genre'
        verbose_name_plural = 'Genres'    

    def __str__(self):
        return self.genreType
    
# ==========================
# ACTORS
# ==========================
class Actor(models.Model):
    actorId = models.AutoField(primary_key=True)
    actorName = models.CharField(max_length=50)

    class Meta:
        db_table = 'actor' # name to be used for the table
        verbose_name = 'Actor'
        verbose_name_plural = 'Actors'

    def __str__(self):
        return self.actorName

# ==========================
# SHOWS
# ==========================
class Show(models.Model):
    SHOW_TYPE_CHOICES = [
        ('Movie', 'Movie'),
        ('TvShow', 'Tv Show'),
    ]

    showId = models.AutoField(primary_key=True)
    showTitle = models.CharField(max_length=50)
    showDescription = models.TextField(blank=True, null=True)
    showType = models.CharField(max_length=10, choices=SHOW_TYPE_CHOICES)
    imageUrl = models.CharField(max_length=255, blank=True, null=True)
    releaseDate = models.DateField(blank=True, null=True)

    # Relationships
    genres = models.ManyToManyField('Genre', related_name='shows')
    actors = models.ManyToManyField('Actor', related_name='shows')

    class Meta:
        db_table = 'show' # name to be used for the table
        verbose_name = 'Show'
        verbose_name_plural = 'Shows'

    def __str__(self):
        return self.showTitle     

# ==========================
# FAVORITES
# ==========================
class Favorite(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    show = models.ForeignKey(Show, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'show')  # ensure one favorite per user-show
        db_table = 'favorite' # name to be used for the table
        verbose_name = 'Favorite'
        verbose_name_plural = 'Favorites'

    def __str__(self):
        return f"{self.user.userName} → {self.show.showTitle}"

# ==========================
# SEASONS
# ==========================
class Season(models.Model):
    seasonId = models.AutoField(primary_key=True)
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='seasons')
    seasonNumber = models.IntegerField()
    seasonTitle = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = 'season' # name to be used for the table
        verbose_name = 'Season'
        verbose_name_plural = 'Seasons'

    def __str__(self):
        return f"{self.show.showTitle} - Season {self.seasonNumber}"

# ==========================
# EPISODES
# ==========================
class Episode(models.Model):
    episodeId = models.AutoField(primary_key=True)
    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name='episodes')
    episodeNumber = models.IntegerField()
    episodeTitle = models.CharField(max_length=255)
    episodeDescription = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'episode' # name to be used for the table
        verbose_name = 'Episode'
        verbose_name_plural = 'Episodes'

    def __str__(self):
        return f"{self.season.show.showTitle} - S{self.season.seasonNumber}E{self.episodeNumber}"    
    
# ==========================
# RATINGS
# ==========================
class Rating(models.Model):
    ratingId = models.AutoField(primary_key=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='ratings')
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='ratings')
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )

    class Meta:
        db_table = 'rating' # name to be used for the table
        verbose_name = 'Rating'
        verbose_name_plural = 'Ratings'

    def __str__(self):
        return f"{self.show.showTitle} ({self.rating}/10 by {self.user.userName})"               
