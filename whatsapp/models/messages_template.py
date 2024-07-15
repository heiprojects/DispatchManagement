from django.db import models
from .supported_language import Language
from .message_code import MessageCode


# Table for WhatsApp Reply List Message
class WhatsAppReplyListMessage(models.Model):
    id = models.AutoField(primary_key=True)
    question_type = models.CharField(max_length=255)
    body = models.TextField()
    footer = models.TextField()
    button_title = models.CharField(max_length=255)
    rows = models.JSONField()  # Storing list of rows as JSON


# Table for WhatsApp Buttons Message
class WhatsAppButtonsMessage(models.Model):
    id = models.AutoField(primary_key=True)
    question_type = models.CharField(max_length=255)
    body = models.TextField()
    footer = models.TextField()
    buttons = models.JSONField()  # Storing list of buttons as JSON
    ids_suffix = models.JSONField()  # Storing list of id suffixes as JSON
    button_message = models.TextField()
    max_length = models.IntegerField(default=1024)


# Table for WhatsApp Audio Message
class WhatsAppAudioMessage(models.Model):
    id = models.AutoField(primary_key=True)
    media = models.FileField(upload_to='media/')
    reply_message_id = models.CharField(max_length=255, null=True, blank=True)


# Table for WhatsApp Template Message
class WhatsAppTemplateMessage(models.Model):
    id = models.AutoField(primary_key=True)
    template_name = models.CharField(max_length=255)
    language_code = models.ForeignKey(Language, on_delete=models.PROTECT)
    template_text = models.TextField()
    scheduled_time = models.TextField()


# Table for WhatsApp Location Request Message
class WhatsAppLocationRequestMessage(models.Model):
    id = models.AutoField(primary_key=True)
    text = models.TextField()


# Table for WhatsApp Location Message
class WhatsAppLocationMessage(models.Model):
    id = models.AutoField(primary_key=True)
    latitude = models.CharField(max_length=50)
    longitude = models.CharField(max_length=50)
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True)


# Table for WhatsApp Link Message
class WhatsAppLinkMessage(models.Model):
    id = models.AutoField(primary_key=True)
    text = models.TextField()
    url = models.URLField()
    display_text = models.CharField(max_length=255)
