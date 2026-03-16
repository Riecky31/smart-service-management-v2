from django.db import models

class Technician(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20)
    skillset = models.TextField()
    availability = models.BooleanField(default=True)

    def __str__(self):
        return self.name