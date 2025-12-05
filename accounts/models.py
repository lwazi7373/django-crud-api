from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
"""
Custom User model extending Django's AbstractUser.(We are inheriting django's auth functionality)
Even though we're not adding extra fields now, this gives us flexibility for the future and is best practice.
Fields inherited from AbstractUser:
- username
- email
- password (hashed automatically)
- first_name, 
- last_name
- is_active,
- is_staff,
- is_superuser
- date_joined,
- last_login
"""
class CustomUser(AbstractUser): # remember to notify django on the config/settings.py
    
    # These aere the rules that the incoming data, that will populate this table need to adhere to 
    username = models.CharField(max_length=50, unique=True)  
    email = models.EmailField(unique=True)  

    # Removing, first_name and last_name because we don't need them here
    first_name = None
    last_name = None

    # CRITICAL - Django auth will break without these: (SO YOU CANNOT REMOVE THESE)
    # - username       # Used for login (unless you change USERNAME_FIELD)
    # - password       # Stores hashed password (required for authentication)
    # - is_active      # Django checks this during login
    # - is_staff       # Required for admin access
    # - is_superuser   # Required for permissions system

    # You can add extra fields in the future like: (If/ when needed)
    # bio = models.TextField(blank=True)
    # profile_image = models.URLField(blank=True)
    
    # The Meta class contains metadata (information about the model) that tells Django how to handle the model.
    # It doesn't define database fields—it defines behavior and settings.
    class Meta:
        db_table = 'users' # name to be used for the table
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return self.username
