from django.db import models

class ConversationFlow(models.Model):
    id = models.AutoField(primary_key=True)
    #Table maybe required to be defined
    type = models.CharField(primary_key=True, max_length=100)
    content = models.TextField()
