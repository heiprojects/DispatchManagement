import hashlib
import hmac
import json
from django.http import HttpRequest, JsonResponse, HttpResponse
from config import WHATSAPP_VERIFY_TOKEN, WHATSAPP_APP_SECRET_KEY, WHATSAPP_PHONE_NUMBER_ID
from .tasks import schedule_whatsapp_initial_trigger
from WhatsappAPI import get_phone_number_id_from_payload
from Logger import logger


def index(request: HttpRequest):
    if request.method == "POST":
        return did_receive_message(request)
    elif request.method == "GET":
        return validate(request)
    else:
        return JsonResponse(status=405, data={"result": "Method not allowed"})


def validate(request: HttpRequest):
    challenge = request.GET.get("hub.challenge")
    mode = request.GET.get("hub.mode")
    verify_token = request.GET.get("hub.verify_token")

    if mode == "subscribe" and challenge and verify_token == WHATSAPP_VERIFY_TOKEN:
        return HttpResponse(status=200, content=challenge)
    return JsonResponse(status=400, data={"result": "verification failed"})


def did_receive_message(request: HttpRequest):
    try:
        # Verify the request signature
        signature = request.headers.get('X-Hub-Signature-256')
        request_body = request.body.decode('utf-8')

        if not verify_signature(WHATSAPP_APP_SECRET_KEY, request_body, signature):
            logger.warning("Invalid signature")
            return JsonResponse(status=400, data={"result": "invalid signature"})

        # Process the request body
        data = json.loads(request_body)
        phone_number_id = get_phone_number_id_from_payload(data)

        if phone_number_id == WHATSAPP_PHONE_NUMBER_ID:
            # Schedule a task based on the message received
            schedule_whatsapp_initial_trigger(data)

        return JsonResponse(status=200, data={"result": "message received"})
    except Exception as e:
        logger.error(f"Error processing the message: {str(e)}")
        return JsonResponse(status=500, data={"result": "internal server error"})


def verify_signature(secret, payload, signature):
    expected_signature = 'sha256=' + hmac.new(secret.encode(), payload.encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected_signature, signature)



def did_receive_message(request: HttpRequest):
    if not validate_phone_number(request):
        return JsonResponse(status=200, data={"result": "Ignoring request for this phone number"})

    if not validate_request(payload=request.body, signature=request.headers.get("X-Hub-Signature-256")):
        return JsonResponse(status=401, data={"result": "auth failed"})

    requestJSON = json.loads(request.body)
    schedule_whatsapp_initial_trigger.delay(requestJSON)
    return JsonResponse(status=200, data={"result": "Message Received"})


def validate_request(payload: bytes, signature: str) -> bool:
    if payload and signature:
        signature = signature.removeprefix("sha256=")
        digest = hmac.new(WHATSAPP_APP_SECRET_KEY.encode("utf-8"), payload, hashlib.sha256).hexdigest()
        return hmac.compare_digest(signature, digest)
    return False


def validate_phone_number(request: HttpRequest) -> bool:
    payload = json.loads(request.body)
    phone_number = get_phone_number_id_from_payload(payload)
    return WHATSAPP_PHONE_NUMBER_ID == phone_number
