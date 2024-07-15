from django.db import models
from .intervention_type import InterventionType


class MessageCode(models.Model):
    id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=255)
    intervention_type = models.ForeignKey(InterventionType, on_delete=models.PROTECT)
