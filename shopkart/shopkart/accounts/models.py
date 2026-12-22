from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(unique=True)

class UserProfile(models.Model):
    user = models.OneToOneField(User, models.CASCADE, related_name="profile")
    phone = models.CharField(max_length=15, blank=True)

class Address(models.Model):
    user = models.ForeignKey(User, models.CASCADE, related_name="addresses")
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    line = models.CharField("Street address", max_length=250)
    city = models.CharField(max_length=80)
    state = models.CharField(max_length=80)
    pincode = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.full_name}, {self.line}, {self.city}, {self.state} {self.pincode} ({self.phone})"
