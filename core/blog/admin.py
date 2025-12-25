from django.contrib import admin
from .models import Category, Post
# Register your models here.

class PostAdmin(admin.ModelAdmin):
    list_display = ('auther','title','status','category','created_date')

admin.site.register(Category)
admin.site.register(Post)