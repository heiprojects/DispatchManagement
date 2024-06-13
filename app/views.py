import hashlib
import hmac
import json
from django.http import HttpRequest, JsonResponse, HttpResponse
from Logger import logger


def index(request: HttpRequest):
    if request.method == "POST":
        # return did_receive_message(request)
        None
    elif request.method == "GET":
        # return validate(request)
        None
