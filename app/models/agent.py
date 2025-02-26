from django.db import models
from .stations import Station
from .genders import Genders
from .admin import Admin
from .roles import Roles


class Agent(models.Model):
    id = models.AutoField(primary_key=True)
    admin = models.ForeignKey(Admin, on_delete=models.PROTECT, null=False)
    name = models.CharField(max_length=100, null=False)
    phone = models.CharField(max_length=50, null=False)
    gender = models.ForeignKey(Genders, on_delete=models.PROTECT, null=False)
    date_of_birth = models.DateField(null=False)
    station = models.ForeignKey(Station, on_delete=models.PROTECT, null=False)
    role = models.ForeignKey(Roles, on_delete=models.PROTECT, null=True)
    has_car_available = models.BooleanField(default=True)
    is_busy = models.BooleanField(default=False, null=True)
    is_active = models.BooleanField(default=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
