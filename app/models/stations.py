from django.db import models
from django.contrib.gis.db import models as location_model


class Station(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, null=False)
    location = location_model.PointField(srid=4326, null=True)
    is_active = models.BooleanField(default=True, null=False)