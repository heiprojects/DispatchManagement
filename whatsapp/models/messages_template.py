from django.db import models
from .supported_language import Language
from .message_buttons_flow import MessageButtonFlow


# Table for Whatsapp Message
class WhatsAppTextMessage(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.TextField(null=True)
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    body = models.CharField(max_length=255)

    def __str(self):
        return f"{self.language.language} - {self.title}"


# Table for WhatsApp Reply List Message
class WhatsAppReplyListMessage(models.Model):
    id = models.AutoField(primary_key=True)
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    title = models.TextField(null=True)
    body = models.TextField()
    list_title = models.TextField()

    def __str__(self):
        return f"{self.language.language} - {self.title}"


class WhatsAppReplyListMessageButtons(models.Model):
    id = models.AutoField(primary_key=True)
    message = models.ForeignKey(WhatsAppReplyListMessage, on_delete=models.PROTECT)
    button_flow = models.ForeignKey(MessageButtonFlow, on_delete=models.PROTECT, related_name='reply_list_message_button_link')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['message', 'button_flow'], name="unique_message_button_flow")
        ]


# Table for WhatsApp Buttons Message
class WhatsAppButtonsMessage(models.Model):
    id = models.AutoField(primary_key=True)
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    title = models.TextField(null=True)
    body = models.TextField()

    def __str__(self):
        return f"{self.language.language} - {self.title}"


class WhatsAppButtonsMessageButtons(models.Model):
    id = models.AutoField(primary_key=True)
    message = models.ForeignKey(WhatsAppButtonsMessage, on_delete=models.PROTECT)
    button_flow = models.ForeignKey(MessageButtonFlow, on_delete=models.PROTECT, related_name='buttons_message_button_link')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['message', 'button_flow'], name="unique_buttons_message_button_flow")
        ]


# Table for WhatsApp Audio Message
class WhatsAppAudioMessage(models.Model):
    id = models.AutoField(primary_key=True)
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    media = models.FileField(upload_to='media/')
    reply_message_id = models.CharField(max_length=255, null=True, blank=True)



# Table for WhatsApp Template Message
class WhatsAppTemplateMessage(models.Model):
    id = models.AutoField(primary_key=True)
    template_name = models.CharField(max_length=255)
    language_code = models.ForeignKey(Language, on_delete=models.PROTECT)
    location_name = models.TextField(null=True)
    address = models.TextField(null=True)
    template_text = models.TextField(null=True)
    patient_text = models.TextField(null=True)
    case = models.TextField(null=True)
    scheduled_time = models.TextField(null=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['template_name', 'language_code'], name="unique_template_name_language_code")
        ]


# Table for WhatsApp Location Request Message
class WhatsAppLocationRequestMessage(models.Model):
    id = models.AutoField(primary_key=True)
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    text = models.TextField()



# Table for WhatsApp Location Message
class WhatsAppLocationMessage(models.Model):
    id = models.AutoField(primary_key=True)
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    latitude = models.CharField(max_length=50)
    longitude = models.CharField(max_length=50)
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['language', 'latitude', 'longitude', 'name'], name="unique_language_latitude_longitude_name")
        ]


# Table for WhatsApp Link Message
class WhatsAppLinkMessage(models.Model):
    id = models.AutoField(primary_key=True)
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    text = models.TextField()
    url = models.URLField()
    display_text = models.CharField(max_length=255)

