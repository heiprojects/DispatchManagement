from django.db import models
from django.contrib.gis.db import models as location_model
from .admin import Admin


class Patient(models.Model):
    id = models.AutoField(primary_key=True)
    admin = models.ForeignKey(Admin, on_delete=models.PROTECT, null=False)
    name = models.CharField(max_length=100, null=False)
    date_of_birth = models.DateTimeField(null=False)
    location = location_model.PointField(srid=4326, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
