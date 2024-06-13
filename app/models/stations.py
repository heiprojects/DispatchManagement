from django.db import models


class Station(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, null=False)
    location = models.CharField(max_length=100, null=False)
    is_active = models.BooleanField(default=True, null=False)