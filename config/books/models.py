from django.db import models

class Book (models.Model):
    pealkiri = models.CharField(max_length=255)
    autor = models.CharField(max_length=255)
    aasta = models.IntegerField()
    staatus = models.BooleanField()
    zanr = models.CharField(max_length=100, default='Muu')
