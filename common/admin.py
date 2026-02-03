from django.contrib import admin
from .models import Maqola, Comment, Like, Category
# Register your models here.

admin.site.register(Maqola)
admin.site.register(Comment)
admin.site.register(Like)
admin.site.register(Category)