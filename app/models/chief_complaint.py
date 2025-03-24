from django.db import models


class ChiefComplaint(models.Model):
    id = models.AutoField(primary_key=True)
    type = models.CharField(max_length=100)
