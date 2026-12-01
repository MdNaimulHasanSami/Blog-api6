from django.db import models
from django.conf import settings

class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Blog(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    is_published = models.BooleanField(default=False)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="blogs"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title



class Comment(models.Model):
    blog = models.ForeignKey(
        Blog,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='user_comments'
    )

    content = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Comment by {self.user} on {self.blog}"


class BlogReaction(models.Model):
    REACTION_CHOICES=(
        ('like','Like'),
        ('dislike','Dislike'),
    )
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='blog_reactions')
    blog=models.ForeignKey(Blog,on_delete=models.CASCADE,related_name='reactions')
    reaction=models.CharField(
        max_length=10,
        choices=REACTION_CHOICES
        )
    created_at = models.DateTimeField(auto_now_add=True)

