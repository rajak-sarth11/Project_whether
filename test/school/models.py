from django.db import models
class Sheet(models.Model):
    name = models.CharField(max_length=200)
    grade = models.CharField(max_length=200)
    roll_no = models.CharField(max_length=50, unique=True)
    science = models.PositiveIntegerField(default=0)
    hindi = models.PositiveIntegerField(default=0)
    english = models.PositiveIntegerField(default=0)
    math = models.PositiveIntegerField(default=0)
    total = models.PositiveIntegerField(default=0)
    percentage = models.PositiveIntegerField(default=0)