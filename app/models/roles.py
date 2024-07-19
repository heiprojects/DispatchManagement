from django.db import models


class Roles(models.Model):
    id = models.AutoField(primary_key=True)
    role = models.CharField(max_length=100, null=False)


    def __str__(self):
        return self.role
