from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=255)
    founded_year = models.IntegerField()
    description = models.TextField()

class Car(models.Model):
    name = models.CharField(max_length=255)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    colour = models.CharField(max_length=55)
    weigth = models.IntegerField()
    mileage = models.IntegerField()
    engine_capacity = models.CharField(max_length=100)
    transmission = models.CharField(max_length=55)

    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)

