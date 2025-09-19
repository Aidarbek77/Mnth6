from django.db import models
from django.conf import settings
from common.validators import validate_user_age

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def clean(self):
        validate_user_age(self.owner)

    def __str__(self):
        return self.name
