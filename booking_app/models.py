from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title
    
class Room(models.Model):
    number = models.IntegerField()
    capacity = models.IntegerField()
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="rooms")
    price = models.FloatField()
    image = models.ImageField(upload_to="rooms", null=True)

    def __str__(self):
        return 'Room №{self.number} for {self.capacity} visitor(s)'
    
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name = "bookings")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name = "bookings")
    start_time = models.DateField()
    end_time = models.DateField()
    creation_time = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.room.number}"