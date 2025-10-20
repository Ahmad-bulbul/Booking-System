

from django.db import models
from hotel.models import hotel

# Create your models here.

class room(models.Model):
    room_types=(

        ("single","Single"),
        ("double","Double"),
        ("suite","Suite"),
    )

    hotel = models.ForeignKey(hotel,related_name="rooms",on_delete=models.CASCADE)
    RoomType = models.CharField(max_length=20,choices=room_types)
    RoomNumber = models.CharField(max_length=50)
    PricePerNight = models.DecimalField(max_digits=8,decimal_places=2)
    IsAvailable = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.hotel.name} - {self.RoomNumber} - {self.RoomType}"
