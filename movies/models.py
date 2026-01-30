from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=255)  # Название
    description = models.TextField()          # Описание
    year = models.IntegerField()              # Год выпуска
    rating = models.FloatField()              # Рейтинг

    def __str__(self):
        return self.title

