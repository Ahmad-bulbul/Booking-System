from django.db import models

# Create your models here.


class hotel(models.Model):
    name = models.CharField(max_length=50)
    location = models.CharField(max_length=255)
    description = models.TextField()  
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.name