from django.db import models

class Director(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True, default="")

    class Meta:
        db_table = 'directors'
    
    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class Movie(models.Model):
    name = models.CharField(max_length=100)    
    release_date = models.DateField()
    language = models.CharField(max_length=100)
    director = models.ForeignKey(Director, on_delete=models.CASCADE, related_name='movies')

    class Meta:
        db_table = 'movies'

    def __str__(self):
        return f'{self.name}'

