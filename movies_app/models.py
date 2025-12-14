from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.contrib.auth.models import User

class Movie(models.Model):

    title = models.CharField(max_length=40, unique=True)

    year = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1950),
            MaxValueValidator(2025),
        ]
    )

    image_path = models.CharField(max_length=100)

    genre = models.CharField(max_length=100)

    review_by = models.ForeignKey(User, on_delete=models.CASCADE)

    rating = models.PositiveSmallIntegerField(choices=(
        (1, "🍿"),
        (2, "🍿🍿"),
        (3, "🍿🍿🍿"),
        (4, "🍿🍿🍿🍿"),
        (5, "🍿🍿🍿🍿🍿"),
    ))

# Create your models here.
