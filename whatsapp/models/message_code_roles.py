from django.db import models
from .message_code import MessageCode
from app.models.roles import Roles


class MessageCodeRoles(models.Model):
    id = models.AutoField(primary_key=True)
    message_code = models.ForeignKey(MessageCode, on_delete=models.PROTECT, related_name='current_message_code')
    roles = models.ForeignKey(Roles, on_delete=models.PROTECT)