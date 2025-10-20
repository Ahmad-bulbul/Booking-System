from django.db import models
from user.models import User
from room.models import room

# Create your models here.



class booking(models.Model):

    STATUS_CHOICES=(
        ("pending","Pending"),
        ("confirmed","Confirmed"),
        ("cancelled","Cancelled"),
    )
    user = models.ForeignKey(User,related_name="booking",on_delete=models.CASCADE,null=True,blank=True)
    room = models.ForeignKey(room,related_name="booking",on_delete=models.CASCADE)
    CheckIn = models.DateField()
    CheckOut = models.DateField()
    status = models.CharField(max_length=20,choices = STATUS_CHOICES,default="pending")

    def __str__(self):
         return f"{self.user.username} - {self.room} ({self.check_in} to {self.check_out})"

