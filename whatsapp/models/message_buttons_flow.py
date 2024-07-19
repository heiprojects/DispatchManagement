from django.db import models
from .message_code_roles import MessageCodeRoles
from .message_code import MessageCode
from .message_button import MessageButton


class MessageButtonFlow(models.Model):
    id = models.AutoField(primary_key=True)
    message_code_roles = models.ForeignKey(MessageCodeRoles, on_delete=models.PROTECT, related_name='message_buttons_flow_link')
    message_button = models.ForeignKey(MessageButton, on_delete=models.PROTECT)
    ids_suffix = models.ForeignKey(MessageCode, on_delete=models.PROTECT, null=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['message_code_roles', 'message_button', 'ids_suffix'], name='unique_message_code_roles_message_button_ids_suffix')
        ]

    def __str__(self):
        return f"{self.message_code_roles} - {self.message_button.name} - {self.ids_suffix}"