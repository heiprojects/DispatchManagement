from django.db import models


class Genders(models.Model):
    id = models.AutoField(primary_key=True)
    gender = models.CharField(max_length=100, null=False)
