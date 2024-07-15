from django.db import models

class MessageCode(models.Model):
    id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=255)