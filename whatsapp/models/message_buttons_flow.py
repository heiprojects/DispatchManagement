from django.db import models
from .message_code_roles import MessageCodeRoles
from .message_code import MessageCode
from .message_button import MessageButton


class MessageButtonFlow(models.Model):
    id = models.AutoField(primary_key=True)
    message_code_roles = models.ForeignKey(MessageCodeRoles, on_delete=models.PROTECT, related_name='message_buttons_flow_link')
    message_button = models.ForeignKey(MessageButton, on_delete=models.PROTECT)
    ids_suffix = models.ForeignKey(MessageCode, on_delete=models.PROTECT, null=True)
