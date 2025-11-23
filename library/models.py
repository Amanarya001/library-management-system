# accounts/models.py

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from django.utils import timezone
timezone.now



class CustomUser(AbstractUser):
    
    email = models.EmailField(unique=True)
    address = models.TextField(null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.username



# Optional: Category table for dropdown
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Book(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="library/images/", null=True, blank=True)
    is_borrowed = models.BooleanField(default=False)
    category = models.CharField(max_length=50)
    borrowed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,   # Use this instead of User
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='borrowed_books'
    )
    borrow_count = models.PositiveIntegerField(default=0)  # new field
    def __str__(self):
        return self.title   




