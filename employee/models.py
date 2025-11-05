from django.db import models

class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    addresses = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"{self.first_name}"
