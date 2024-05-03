from django.db import models

class DispatchEvent(models.Model):
    id = models.AutoField(primary_key=True)
    location = models.CharField(primary_key=True, max_length=100)
    # agents = models.
    status = models.BooleanField(null=False)
    time = models.DateTimeField(null=False)