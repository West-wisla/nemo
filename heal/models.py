from django.db import models

class Albs(models.Model):
    title = models.CharField("album title", max_length=145)
    year = models.PositiveIntegerField("year")
    song = models.CharField("song", max_length=145)

    class Meta:
        db_table = "album"
        verbose_name = "alb"

    def __str__(self):
        return f"{self.title} ({self.year})"
    
    