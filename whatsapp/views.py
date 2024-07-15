import hashlib
import hmac
import json
from django.http import HttpRequest, JsonResponse, HttpResponse, HttpResponseBadRequest
from config import WHATSAPP_VERIFY_TOKEN, WHATSAPP_APP_SECRET_KEY, WHATSAPP_PHONE_NUMBER_ID
from .tasks import schedule_whatsapp_initial_trigger
from whatsapp.whatsapp_api import get_phone_number_id_from_payload
from logger import logger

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
