from django.db import models

# Create your models here.
from django.db import models


class Vegetable(models.Model):
    vegetable_name = models.CharField(max_length=50)

    def __str__(self):
        return self.vegetable_name


class Fruit(models.Model):
    fruit_name = models.CharField(max_length=50)

    def __str__(self):
        return self.fruit_name


class Sweet(models.Model):
    sweet_name = models.CharField(max_length=50)

    def __str__(self):
        return self.sweet_name
