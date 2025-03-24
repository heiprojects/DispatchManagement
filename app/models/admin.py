from django.db import models
from .roles import Roles
from .stations import Station


class Admin(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100, null=False)
    password = models.CharField(max_length=100, null=False)
    role = models.ForeignKey(Roles, on_delete=models.PROTECT, null=False)
    station = models.ForeignKey(Station, on_delete=models.PROTECT, null=False)
    is_active = models.BooleanField(default=True, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['password']