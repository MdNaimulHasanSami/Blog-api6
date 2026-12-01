from .models import users
from rest_framework import serializers

class register_user(serializers.ModelSerializer):
    class Meta:
        model=users
        fields=['email','name','address']