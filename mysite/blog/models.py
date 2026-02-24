from django.contrib.auth.models import User
from django.db import models

class Post(models.Model):
    title = models.CharField()
    content = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title