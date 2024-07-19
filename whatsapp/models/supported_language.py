from django.db import models


# Table for WhatsApp Reply List Message
class Language(models.Model):
    id = models.AutoField(primary_key=True)
    language = models.CharField(max_length=255)

    def __str__(self):
        return self.language