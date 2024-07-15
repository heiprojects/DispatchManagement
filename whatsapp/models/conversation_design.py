from django.db import models
from .supported_language import Language
from .intervention_type import InterventionType
from .message_type import MessageType
from .messages_template import *


class ConversationArchitecture(models.Model):
    id = models.AutoField(primary_key=True)
    message_type = models.ForeignKey(MessageType, on_delete=models.PROTECT)
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    intervention_type = models.ForeignKey(InterventionType, on_delete=models.PROTECT)
    reply_list_message = models.ForeignKey(WhatsAppReplyListMessage, on_delete=models.PROTECT, null=True, blank=True)
    buttons_message = models.ForeignKey(WhatsAppButtonsMessage, on_delete=models.PROTECT, null=True, blank=True)
    audio_message = models.ForeignKey(WhatsAppAudioMessage, on_delete=models.PROTECT, null=True, blank=True)
    template_message = models.ForeignKey(WhatsAppTemplateMessage, on_delete=models.PROTECT, null=True, blank=True)
    location_request_message = models.ForeignKey(WhatsAppLocationRequestMessage, on_delete=models.PROTECT, null=True,
                                                 blank=True)
    location_message = models.ForeignKey(WhatsAppLocationMessage, on_delete=models.PROTECT, null=True, blank=True)
    link_message = models.ForeignKey(WhatsAppLinkMessage, on_delete=models.PROTECT, null=True, blank=True)
