from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    full_name = models.CharField(max_length=15,)
    phone = models.CharField(max_length=15,unique=True)
    edu = models.CharField(max_length=15,null=True,blank=True)
