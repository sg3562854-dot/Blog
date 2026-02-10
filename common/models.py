from django.db import models
from users.models import ProfileUser
from django.utils import timezone
from ckeditor.fields import RichTextField

class Maqola(models.Model):
    title = models.CharField()
    subtitle = models.CharField()
    content = RichTextField()
    created_at = models.DateTimeField(default=timezone.now) 
    views = models.PositiveIntegerField(default=True)
    category = models.ForeignKey("Category", on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title}"
    

class Comment(models.Model):
    user = models.ForeignKey(ProfileUser, on_delete=models.CASCADE)  
    maqola = models.ForeignKey("Maqola", on_delete=models.CASCADE)
    vaqti = models.DateTimeField(default=timezone.now)
    AdminReply = models.CharField(blank=True)
    comment = models.TextField()
    status = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user}"

class Like(models.Model):
    user = models.ForeignKey(ProfileUser, on_delete=models.CASCADE)  
    maqola = models.ForeignKey("Maqola", on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.maqola}"

class Category(models.Model):
    name = models.CharField()

    def __str__(self):
        return f"{self.name}"