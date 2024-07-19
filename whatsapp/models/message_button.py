from django.db import models


class MessageButton(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['name'],name="message_button_unique_name")
        ]

    def __str__(self):
        return self.name