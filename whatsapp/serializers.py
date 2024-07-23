from rest_framework import serializers
from .models import (
    InterventionType, MessageButton, MessageType, MessageCode, MessageCodeRoles,
    MessageButtonFlow, WhatsAppTextMessage, WhatsAppReplyListMessage,
    WhatsAppReplyListMessageButtons, WhatsAppButtonsMessage,
    WhatsAppButtonsMessageButtons, WhatsAppAudioMessage,
    WhatsAppTemplateMessage, WhatsAppLocationRequestMessage,
    WhatsAppLocationMessage, WhatsAppLinkMessage, Language
)
from app.models import Roles

class InterventionTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = InterventionType
        fields = '__all__'

class MessageButtonSerializer(serializers.ModelSerializer):
    class Meta:
        model = MessageButton
        fields = '__all__'

class MessageTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = MessageType
        fields = '__all__'

class MessageCodeSerializer(serializers.ModelSerializer):
    intervention_type_name = serializers.CharField(source='intervention_type.name', read_only=True)
    message_type_name = serializers.CharField(source='message_type.name', read_only=True)

    class Meta:
        model = MessageCode
        fields = ['id', 'code', 'intervention_type', 'intervention_type_name', 'message_type', 'message_type_name']

class MessageCodeRolesSerializer(serializers.ModelSerializer):
    message_code_name = serializers.CharField(source='message_code.code', read_only=True)
    roles_name = serializers.CharField(source='roles.role', read_only=True)

    class Meta:
        model = MessageCodeRoles
        fields = ['id', 'message_code', 'message_code_name', 'roles', 'roles_name']

class MessageButtonFlowSerializer(serializers.ModelSerializer):
    message_code_roles_name = serializers.CharField(source='message_code_roles.message_code.code', read_only=True)
    message_button_name = serializers.CharField(source='message_button.name', read_only=True)
    ids_suffix_name = serializers.CharField(source='ids_suffix.code', read_only=True, allow_null=True)

    class Meta:
        model = MessageButtonFlow
        fields = ['id', 'message_code_roles', 'message_code_roles_name', 'message_button', 'message_button_name', 'ids_suffix', 'ids_suffix_name']

class WhatsAppTextMessageSerializer(serializers.ModelSerializer):
    language_name = serializers.CharField(source='language.language', read_only=True)

    class Meta:
        model = WhatsAppTextMessage
        fields = ['id', 'language', 'language_name', 'body']

class WhatsAppReplyListMessageSerializer(serializers.ModelSerializer):
    language_name = serializers.CharField(source='language.language', read_only=True)

    class Meta:
        model = WhatsAppReplyListMessage
        fields = ['id', 'language', 'language_name', 'title', 'body', 'list_title']

class WhatsAppReplyListMessageButtonsSerializer(serializers.ModelSerializer):
    message_body = serializers.CharField(source='message.body', read_only=True)
    button_flow_name = serializers.CharField(source='button_flow.message_button.name', read_only=True)

    class Meta:
        model = WhatsAppReplyListMessageButtons
        fields = ['id', 'message', 'message_body', 'button_flow', 'button_flow_name']

class WhatsAppButtonsMessageSerializer(serializers.ModelSerializer):
    language_name = serializers.CharField(source='language.language', read_only=True)

    class Meta:
        model = WhatsAppButtonsMessage
        fields = ['id', 'language', 'language_name', 'title', 'body']

class WhatsAppButtonsMessageButtonsSerializer(serializers.ModelSerializer):

    class Meta:
        model = WhatsAppButtonsMessageButtons
        fields = ['id', 'message', 'button_flow']

class WhatsAppAudioMessageSerializer(serializers.ModelSerializer):
    language_name = serializers.CharField(source='language.language', read_only=True)

    class Meta:
        model = WhatsAppAudioMessage
        fields = ['id', 'language', 'language_name', 'media', 'reply_message_id']

class WhatsAppTemplateMessageSerializer(serializers.ModelSerializer):
    language_code_name = serializers.CharField(source='language_code.language', read_only=True)

    class Meta:
        model = WhatsAppTemplateMessage
        fields = ['id', 'template_name', 'language_code', 'language_code_name', 'location_name', 'address', 'template_text', 'patient_text', 'case', 'scheduled_time']

class WhatsAppLocationRequestMessageSerializer(serializers.ModelSerializer):
    language_name = serializers.CharField(source='language.language', read_only=True)

    class Meta:
        model = WhatsAppLocationRequestMessage
        fields = ['id', 'language', 'language_name', 'text']

class WhatsAppLocationMessageSerializer(serializers.ModelSerializer):
    language_name = serializers.CharField(source='language.language', read_only=True)

    class Meta:
        model = WhatsAppLocationMessage
        fields = ['id', 'language', 'language_name', 'latitude', 'longitude', 'name', 'address']

class WhatsAppLinkMessageSerializer(serializers.ModelSerializer):
    language_name = serializers.CharField(source='language.language', read_only=True)

    class Meta:
        model = WhatsAppLinkMessage
        fields = ['id', 'language', 'language_name', 'text', 'url', 'display_text']

class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = '__all__'
