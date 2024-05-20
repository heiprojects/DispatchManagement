from django.db import models
from .stations import Station
from .admin import Admin


class Instrument(models.Model):
    id = models.AutoField(primary_key=True)
    admin = models.ForeignKey(Admin, on_delete=models.PROTECT, null=False)
    name = models.CharField(max_length=100, null=False)
    quantity = models.IntegerField(null=False)
    station = models.ForeignKey(Station, on_delete=models.PROTECT, null=False)
    is_deleted = models.BooleanField(default=True, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
