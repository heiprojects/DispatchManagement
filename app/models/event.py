from django.db import models
from .chief_complaint import ChiefComplaint
from .admin import Admin
from .patient import Patient


class Event(models.Model):
    id = models.AutoField(primary_key=True)
    admin = models.ForeignKey(Admin, on_delete=models.PROTECT, null=False)
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, null=False)
    chief_complaint = models.ForeignKey(ChiefComplaint, on_delete=models.PROTECT, null=True)
    agents = models.ManyToManyField('Agent', related_name='events')
    time = models.DateTimeField(null=False)
    is_deleted = models.BooleanField(default=False, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
