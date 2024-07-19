import hashlib
import hmac
import json
from django.http import HttpRequest, JsonResponse, HttpResponse, HttpResponseBadRequest
from config import WHATSAPP_VERIFY_TOKEN, WHATSAPP_APP_SECRET_KEY, WHATSAPP_PHONE_NUMBER_ID
from .tasks import schedule_whatsapp_initial_trigger
from whatsapp.whatsapp_api import get_phone_number_id_from_payload
from logger import logger

from rest_framework import viewsets
from .models import (
    InterventionType, MessageButton, MessageType, MessageCode, MessageCodeRoles,
    MessageButtonFlow, WhatsAppTextMessage, WhatsAppReplyListMessage,
    WhatsAppReplyListMessageButtons, WhatsAppButtonsMessage,
    WhatsAppButtonsMessageButtons, WhatsAppAudioMessage,
    WhatsAppTemplateMessage, WhatsAppLocationRequestMessage,
    WhatsAppLocationMessage, WhatsAppLinkMessage, Language
)
from .serializers import (
    InterventionTypeSerializer, MessageButtonSerializer, MessageTypeSerializer,
    MessageCodeSerializer, MessageCodeRolesSerializer, MessageButtonFlowSerializer,
    WhatsAppTextMessageSerializer, WhatsAppReplyListMessageSerializer,
    WhatsAppReplyListMessageButtonsSerializer, WhatsAppButtonsMessageSerializer,
    WhatsAppButtonsMessageButtonsSerializer, WhatsAppAudioMessageSerializer,
    WhatsAppTemplateMessageSerializer, WhatsAppLocationRequestMessageSerializer,
    WhatsAppLocationMessageSerializer, WhatsAppLinkMessageSerializer, LanguageSerializer
)

class InterventionTypeViewSet(viewsets.ModelViewSet):
    queryset = InterventionType.objects.all()
    serializer_class = InterventionTypeSerializer

class MessageButtonViewSet(viewsets.ModelViewSet):
    queryset = MessageButton.objects.all()
    serializer_class = MessageButtonSerializer

class MessageTypeViewSet(viewsets.ModelViewSet):
    queryset = MessageType.objects.all()
    serializer_class = MessageTypeSerializer

class MessageCodeViewSet(viewsets.ModelViewSet):
    queryset = MessageCode.objects.all().select_related('intervention_type', 'message_type')
    serializer_class = MessageCodeSerializer

class MessageCodeRolesViewSet(viewsets.ModelViewSet):
    queryset = MessageCodeRoles.objects.all().select_related('message_code', 'roles')
    serializer_class = MessageCodeRolesSerializer

class MessageButtonFlowViewSet(viewsets.ModelViewSet):
    queryset = MessageButtonFlow.objects.all().select_related('message_code_roles', 'message_button', 'ids_suffix')
    serializer_class = MessageButtonFlowSerializer

class WhatsAppTextMessageViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppTextMessage.objects.all().select_related('language')
    serializer_class = WhatsAppTextMessageSerializer

class WhatsAppReplyListMessageViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppReplyListMessage.objects.all().select_related('language')
    serializer_class = WhatsAppReplyListMessageSerializer

class WhatsAppReplyListMessageButtonsViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppReplyListMessageButtons.objects.all().select_related('message', 'button_flow')
    serializer_class = WhatsAppReplyListMessageButtonsSerializer

class WhatsAppButtonsMessageViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppButtonsMessage.objects.all().select_related('language')
    serializer_class = WhatsAppButtonsMessageSerializer

class WhatsAppButtonsMessageButtonsViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppButtonsMessageButtons.objects.all()
    serializer_class = WhatsAppButtonsMessageButtonsSerializer

class WhatsAppAudioMessageViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppAudioMessage.objects.all().select_related('language')
    serializer_class = WhatsAppAudioMessageSerializer

class WhatsAppTemplateMessageViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppTemplateMessage.objects.all().select_related('language_code')
    serializer_class = WhatsAppTemplateMessageSerializer

class WhatsAppLocationRequestMessageViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppLocationRequestMessage.objects.all().select_related('language')
    serializer_class = WhatsAppLocationRequestMessageSerializer

class WhatsAppLocationMessageViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppLocationMessage.objects.all().select_related('language')
    serializer_class = WhatsAppLocationMessageSerializer

class WhatsAppLinkMessageViewSet(viewsets.ModelViewSet):
    queryset = WhatsAppLinkMessage.objects.all().select_related('language')
    serializer_class = WhatsAppLinkMessageSerializer

class LanguageViewSet(viewsets.ModelViewSet):
    queryset = Language.objects.all()
    serializer_class = LanguageSerializer


def index(request: HttpRequest) -> HttpResponse:
    """Handles incoming requests."""
    if request.method == "POST":
        return did_receive_message(request)
    elif request.method == "GET":
        return validate(request)

def validate(request: HttpRequest) -> HttpResponse:
    """Validates the request for subscription."""
    challenge = request.GET.get("hub.challenge")
    mode = request.GET.get("hub.mode")
    verify_token = request.GET.get("hub.verify_token")
    if mode == "subscribe" and challenge and verify_token == WHATSAPP_VERIFY_TOKEN:
        return HttpResponse(status=200, content=challenge)
    return HttpResponseBadRequest(json.dumps({"result": "verification failed"}), content_type="application/json")

def did_receive_message(request: HttpRequest) -> HttpResponse:
    """Handles incoming messages."""
    if not validate_phone_number(request):
        return JsonResponse(status=200, data={"result": "Ignoring request for this phone number"})

    if not validate_request(payload=request.body, signature=request.headers.get("X-Hub-Signature-256")):
        return JsonResponse(status=401, data={"result": "auth failed"})

    request_json = json.loads(request.body)
    schedule_whatsapp_initial_trigger.delay(request_json)
    return JsonResponse(status=200, data={"result": "Message Received"})

def validate_request(payload: bytes, signature: str) -> bool:
    """Validates the authenticity of the request."""
    if payload and signature:
        signature = signature.removeprefix("sha256=")
        digest = hmac.new(WHATSAPP_APP_SECRET_KEY.encode("utf-8"), payload, hashlib.sha256).hexdigest()
        return hmac.compare_digest(signature, digest)
    return False

def validate_phone_number(request: HttpRequest) -> bool:
    """Validates the phone number."""
    try:
        payload = json.loads(request.body)
        phone_number = get_phone_number_id_from_payload(payload)
        return WHATSAPP_PHONE_NUMBER_ID == phone_number
    except json.JSONDecodeError:
        logger.error("Failed to decode JSON payload in validate_phone_number")
        return False
