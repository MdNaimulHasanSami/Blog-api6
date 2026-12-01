from rest_framework import serializers
from .models import Blog , Category,Comment,BlogReaction




class VlogSerializer(serializers.ModelSerializer):
    class  Meta:
        model=Blog
        fields='__all__'
        read_only_field=['created_at','updated_at']


class CategotySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields='__all__'


class CommmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
        read_only_fields = ['user', 'blog','is_active']


class BlogReactionSerializer(serializers.ModelSerializer):

    class Meta:
        model = BlogReaction
        fields = ['id', 'user', 'blog', 'reaction', 'created_at']
        read_only_fields = ['user', 'blog', 'created_at']