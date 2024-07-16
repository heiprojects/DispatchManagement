from django.db import models


class MessageButton(models.Model):
    id = models.AutoField(primary_key=True)
    button_id = models.CharField(max_length=255)
    name = models.CharField(max_length=255)