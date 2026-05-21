from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from uuid import uuid4
from django.contrib.auth.models import User

# Create your models here.



class Post(models.Model):
    author_name = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    content = models.TextField(max_length=800)
    created_at = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(unique=True, blank=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.author.username}: {self.content[:30]}"
    
    def get_absolute_url(self): 
         return reverse('feed:post_detail', kwargs={'slug': self.slug})

    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = (
                slugify(self.content[:40])
                + "-"
                + str(uuid4())[:8]
            )

        super().save(*args, **kwargs)

