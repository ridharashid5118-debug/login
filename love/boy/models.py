from django.db import models

class Note(models.Model):
    username = models.CharField(max_length=100)
    content = models.TextField()