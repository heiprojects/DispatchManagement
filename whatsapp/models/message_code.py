from django.db import models
from .intervention_type import InterventionType
from .message_type import MessageType
from app.models import Roles


class MessageCode(models.Model):
    id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=255)
    intervention_type = models.ForeignKey(InterventionType, on_delete=models.PROTECT)
    message_type = models.ForeignKey(MessageType, on_delete=models.PROTECT)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['intervention_type', 'code'], name="unique_messagecode_intervention")
        ]

    def __str__(self):
        return self.code