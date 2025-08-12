from django.db import models

# Create your models here.


class UserProfile(models.Model):
    username = models.CharField(max_length=200)
    email = models.EmailField(max_length=500)
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
