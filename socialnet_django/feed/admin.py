from django.contrib import admin
from .models import Post

# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('content', 'created_at', 'updated')
    search_fields =  ('content',)
    list_filter = ('created_at',)
    prepopulated_fields = {'slug': ('content',)}