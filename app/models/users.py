from django.db import models
from .roles import Roles


class Users(models.Model):
    id = models.CharField(primary_key=True, max_length=100)
    role = models.ForeignKey(Roles, on_delete=models.PROTECT, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
