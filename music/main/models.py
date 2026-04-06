from django.db import models

class Genre(models.Model):
    title = models.CharField(max_length=1000, unique=True, verbose_name="Название")
    eng_title = models.CharField(max_length=1000, blank=True, verbose_name="Название на англ.")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    def __str__(self):
        return self.title
    
    class Meta:
        db_table = 'main_genre'

class Track(models.Model):
    title = models.CharField(max_length=500, unique=True)
    duration = models.IntegerField(help_text="Длительность в секундах")
    genres = models.ManyToManyField(Genre)
    audio_file = models.FileField(upload_to='music/tracks/', blank=True, null=True)

    def _str_(self):
        return self.title