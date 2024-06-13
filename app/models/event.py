from django.db import models
from .category import Category
from .admin import Admin
from .event_status import EventStatusType
from .patient import Patient


class Event(models.Model):
    id = models.AutoField(primary_key=True)
    admin = models.ForeignKey(Admin, on_delete=models.PROTECT, null=False)
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, null=False)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, null=False)
    event_status = models.ForeignKey(EventStatusType, on_delete=models.PROTECT, null=False)
    time = models.DateTimeField(null=False)
    is_deleted = models.BooleanField(default=False, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
