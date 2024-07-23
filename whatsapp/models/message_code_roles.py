from django.db import models
from .message_code import MessageCode
from app.models.roles import Roles


class MessageCodeRoles(models.Model):
    id = models.AutoField(primary_key=True)
    message_code = models.ForeignKey(MessageCode, on_delete=models.PROTECT, related_name='message_code_roles_link')
    roles = models.ForeignKey(Roles, on_delete=models.PROTECT)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['message_code', 'roles'], name="unique_messagecoderoles")
        ]

    def __str__(self):
        return f"{self.message_code.code} - {self.roles.role}"
