from django.db import models

# Create your models here.

class ProfileUser(models.Model):
    name = models.CharField(max_length=40)

    username = models.CharField(max_length=40)

    password = models.CharField()

    manzil = models.CharField()      

    def __str__(self):
        return f"{self.name}"           