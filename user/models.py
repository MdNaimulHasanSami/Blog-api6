from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import CustomUserManager
class users(AbstractUser):
    username=None
    email=models.EmailField(unique=True,blank=False,null=False)
    name=models.CharField(max_length=125,blank=True,null=True)
    address=models.CharField(max_length=255,blank=True,null=True)

    USERNAME_FIELD='email'
    REQUIRED_FIELDS=[]
    objects=CustomUserManager()

    def __str__(self):
        return self.email