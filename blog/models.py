from django.db import models

# Create your models here.
class Petshop(models.Model):
    name = models.CharField(max_length=100)
    sot=models.CharField(max_length=100)
    bio = models.TextField()

    def __str__(self):
        return self.name
class Peter(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    img = models.ImageField(upload_to='pets/')
    def __str__(self):
        return self.name



class Email(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    date = models.DateField()  # Sana
    time = models.TimeField()  # Soat

    def __str__(self):
        return f"{self.name} - {self.service}"

