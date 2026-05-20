from django.db import models
class Question(models.Model):
    Name = models.CharField(max_length=200)
    Marks = models.CharField(max_length=200)
   