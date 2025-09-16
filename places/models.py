from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class Place(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    #type = models.CharField(max_length=50)
    location = models.CharField(max_length=200, blank=True, null=True)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    created_at = models.DateTimeField(auto_now_add=True)
    #photo = models.ImageField()

    def __str__(self):
        return self.name
