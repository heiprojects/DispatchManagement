from django.db import models


class Roles(models.Model):
    #admin requestor agent superuser
    id = models.AutoField(primary_key=True)
    role = models.CharField(primary_key=True, max_length=100)
