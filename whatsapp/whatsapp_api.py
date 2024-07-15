import requests
from requests_toolbelt.multipart.encoder import MultipartEncoder
from enum import Enum
from dataclasses import dataclass
from logger import logger
from config import *

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {WHATSAPP_AUTH_KEY}"
}


class WhatsappWebhookEventType(Enum):
    unsupported = "Unsupported"
    receivedTextMessage = "receive_text"
    receivedReactionToMessage = "receive_reaction"
    receivedImage = "receive_image"
    receivedSticker = "receive_sticker"
    receivedQuickReplyButton = "receive_quick_button_reply"
    receivedListReply = "receive_list_reply"
    receivedButtonReply = "receive_button_reply"
    receivedVoiceNote = "receive_audio"


def get_phone_number_id_from_payload(payload: dict) -> str | None:
    value = get_value_dictionary_from_payload(payload)
    if value:
        metadata = value['metadata']
        if metadata:
            return metadata["phone_number_id"]
    return None


def get_value_dictionary_from_payload(payload: dict) -> dict | None:
    entry = payload.get("entry")
    if entry and len(entry) > 0:
        changes = entry[0].get("changes")
        if changes and len(changes) > 0:
            if changes[0].get("field") == "messages":
                value = changes[0].get("value")
                if value:
                    return value
    return None


def get_messages_dictionary_from_payload(payload: dict) -> dict | None:
    value = get_value_dictionary_from_payload(payload)
    if value:
        messages = value.get("messages")
        if messages and len(messages) > 0:
            return messages[0]
    return None


def get_contacts_dictionary_from_payload(payload: dict) -> dict | None:
    value = get_value_dictionary_from_payload(payload)
    if value:
        contacts = value.get("contacts")
        if contacts and len(contacts) > 0:
            return contacts[0]
    return None


def get_message_type_from_payload(payload: dict) -> WhatsappWebhookEventType:
    messages = get_messages_dictionary_from_payload(payload)

    if not messages:
        return WhatsappWebhookEventType.unsupported

    eventType = messages.get("type")
    if eventType == "text":
        return WhatsappWebhookEventType.receivedTextMessage
    elif eventType == "audio":
        return WhatsappWebhookEventType.receivedVoiceNote
    elif eventType == "reaction":
        return WhatsappWebhookEventType.receivedReactionToMessage
    elif eventType == "image":
        return WhatsappWebhookEventType.receivedImage
    elif eventType == "sticker":
        return WhatsappWebhookEventType.receivedSticker
    elif eventType == "button":
        return WhatsappWebhookEventType.receivedQuickReplyButton
    elif eventType == "interactive":
        interactive = messages.get("interactive")
        if interactive:
            interactionType = interactive.get("type")
            if interactionType == "list_reply":
                return WhatsappWebhookEventType.receivedListReply
            elif interactionType == "button_reply":
                return WhatsappWebhookEventType.receivedButtonReply
    elif eventType == "unknown":
        return WhatsappWebhookEventType.unsupported

    return WhatsappWebhookEventType.unsupported


@dataclass
class WhatsappReceiveTextMessagePayload:
    wa_id: str
    message: str
    message_id: str


def get_receive_text_payload(payload: dict) -> None | WhatsappReceiveTextMessagePayload:
    messages = get_messages_dictionary_from_payload(payload)
    contacts = get_contacts_dictionary_from_payload(payload)
    if (not messages) or (not contacts):
        return None

    wa_id = contacts.get("wa_id")
    text = messages.get("text")
    if not text:
        return None
    message = text.get("body")
    message_id = messages.get('id')

    return WhatsappReceiveTextMessagePayload(wa_id=wa_id, message=message, message_id=message_id)


@dataclass
class ReceiveAudioNoteResponse:
    wa_id: str
    message_id: str
    audio_id: str
    audio: bytes = b''


def get_audio(payload: dict) -> None | ReceiveAudioNoteResponse:
    audioNoteResponse = parse_audio_note(payload)
    url = f"https://graph.facebook.com/v19.0/{audioNoteResponse.audio_id}/"

    payload = {}

    audio_url_response = requests.request("GET", url, headers=headers, data=payload)
    audio_url = audio_url_response.json()['url']
    audio_bytes_response = requests.request("GET", audio_url, headers=headers, data=payload)
    audio_bytes = audio_bytes_response

    if audio_bytes:
        return ReceiveAudioNoteResponse(wa_id=audioNoteResponse.wa_id, message_id=audioNoteResponse.message_id,
                                        audio_id=audioNoteResponse.audio_id, audio=audio_bytes.content)
    else:
        raise Exception("Audio not found")


def parse_audio_note(payload: dict) -> None | ReceiveAudioNoteResponse:
    wa_id = None
    contacts = get_contacts_dictionary_from_payload(payload)
    if contacts:
        wa_id = contacts.get("wa_id")

    messages = get_messages_dictionary_from_payload(payload)
    if messages:
        message_id = messages.get('id')
        audio = messages.get("audio")
        if audio:
            audio_id = audio.get("id")
            return ReceiveAudioNoteResponse(wa_id=wa_id, message_id=message_id, audio_id=audio_id)
    return None


@dataclass
class ReceiveUserInteractionResponse:
    wa_id: str
    id: str
    title: str
    message_id: str


def get_interaction_response(payload: dict) -> None | ReceiveUserInteractionResponse:
    wa_id = None
    contacts = get_contacts_dictionary_from_payload(payload)
    if contacts:
        wa_id = contacts.get("wa_id")

    messages = get_messages_dictionary_from_payload(payload)
    if messages:
        message_id = messages.get('id')
        interactive = messages.get("interactive")
        if interactive:
            reply = interactive.get("list_reply") or interactive.get("button_reply")
            if reply:
                rowId = reply.get("id")
                title = reply.get("title")
                if rowId and title and wa_id:
                    return ReceiveUserInteractionResponse(wa_id=wa_id, id=rowId, title=title, message_id=message_id)
    return None


def send_whatsapp_message(to: str, message: str, reply_message_id: str = None):
    API_ENDPOINT = f"{WHATSAPP_API_ENDPOINT}/messages"

    data = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to,
        "type": "text",
        "text": {"preview_url": True, "body": message}
    }

    if reply_message_id:
        data['context'] = {'message_id': reply_message_id}

    r = requests.post(url=API_ENDPOINT, headers=headers, json=data)
    logger.info(f"Whatsapp Send Text Response {r.status_code} {r.text}")
    if r.status_code > 299:
        raise Exception("Whatsapp Send Message Failed")
    return r.json()


def upload_media(media):
    API_ENDPOINT = f"{WHATSAPP_API_ENDPOINT}/media"
    form_data = {
        "file": ("media", media, "audio/mpeg"),
        "messaging_product": "whatsapp",
        "type": "audio/mpeg",
    }
    form_data = MultipartEncoder(fields=form_data)

    _headers = {"Content-Type": form_data.content_type, "Authorization": f"Bearer {WHATSAPP_AUTH_KEY}"}
    r = requests.post(
        API_ENDPOINT,
        headers=_headers,
        data=form_data,
    )
    if r.status_code > 299:
        raise Exception("Whatsapp Upload Audio Failed")
    return r.json()


def send_whatsapp_reply_list_message(question_type: str, wa_id: str, body: str, footer: str, buttonTitle: str,
                                     rows: list[str]):
    API_ENDPOINT = f"{WHATSAPP_API_ENDPOINT}/messages"

    rowsConfig: list = []
    for row in rows:
        rowsConfig.append({"id": f"{question_type}_{row}", "title": row})

    config = {
        "type": "list",
        "footer": {"text": footer},
        "body": {"text": body},
        "action": {
            "button": buttonTitle,
            "sections": [
                {
                    "title": buttonTitle,
                    "rows": rowsConfig
                }
            ]
        }
    }

    data = {
        "messaging_product": "whatsapp",
        "to": wa_id,
        "type": "interactive",
        "interactive": config,
    }

    r = requests.post(url=API_ENDPOINT, headers=headers, json=data)
    if r.status_code > 299:
        raise Exception("Whatsapp Send Reply List Failed")
    return r.json()


def send_whatsapp_buttons_message(question_type: str, wa_id: str, body: str, footer: str, buttons: list[str],
                                  ids_suffix: list[str], button_message: str, max_length=1024):
    if len(body) + len(f"\n\n{button_message}") >= max_length:
        send_whatsapp_message(wa_id, body)
        message = button_message
    else:
        message = body

    API_ENDPOINT = f"{WHATSAPP_API_ENDPOINT}/messages"

    buttonsConfig: list = []
    for idx, button in enumerate(buttons):
        buttonsConfig.append({
            "type": "reply",
            "reply": {"id": f"{question_type}_{ids_suffix[idx]}", "title": button}
        })

    config = {
        "type": "button",
        "footer": {"text": footer},
        "body": {"text": message},
        "action": {
            "buttons": buttonsConfig
        }
    }

    data = {
        "messaging_product": "whatsapp",
        "to": wa_id,
        "type": "interactive",
        "interactive": config,
    }

    r = requests.post(url=API_ENDPOINT, headers=headers, json=data)
    if r.status_code > 299:
        raise Exception(f"Whatsapp Whatsapp Buttons Message Failed {r.text}")
    return r.json()


def send_whatsapp_audio_message(to: str, media, reply_message_id: str = None):
    response = upload_media(media)
    audio_id = response.get("id")
    API_ENDPOINT = f"{WHATSAPP_API_ENDPOINT}/messages"

    data = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to,
        "type": "audio",
        "audio": {"id": audio_id}
    }

    if reply_message_id:
        data['context'] = {'message_id': reply_message_id}

    r = requests.post(url=API_ENDPOINT, headers=headers, json=data)
    if r.status_code > 299:
        raise Exception("Whatsapp Upload Audio Failed")
    return r.json()


def send_whatsapp_template(to: str, template_name: str, language_code: str, template_text: str, scheduled_time: str):
    API_ENDPOINT = f"{WHATSAPP_API_ENDPOINT}/messages"

    data = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to,
        "type": "template",
        "template": {
            "name": template_name,
            "language": {
                "code": language_code
            },
            "components": [
                {
                    "type": "body",
                    "parameters": [
                        {
                            "type": "text",
                            "text": template_text
                        },
                        {
                            "type": "date_time",
                            "date_time": {
                                "fallback_value": scheduled_time
                            }
                        }
                    ]
                }
            ]
        }
    }

    r = requests.post(url=API_ENDPOINT, headers=headers, json=data)
    if r.status_code > 299:
        raise Exception("Whatsapp Send Template Failed")
    return r.json()


def request_location(to: str, text: str):
    API_ENDPOINT = f"{WHATSAPP_API_ENDPOINT}/messages"

    data = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "type": "interactive",
        "to": to,
        "interactive": {
            "type": "location_request_message",
            "body": {
                "text": text
            },
            "action": {
                "name": "send_location"
            }
        }
    }

    r = requests.post(url=API_ENDPOINT, headers=headers, json=data)
    if r.status_code > 299:
        raise Exception("Whatsapp Request Location Failed")
    return r.json()


def send_location(to: str, latitude: str, longitude: str, name: str, address: str = ''):
    API_ENDPOINT = f"{WHATSAPP_API_ENDPOINT}/messages"

    data = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to,
        "type": "location",
        "location": {
            "latitude": latitude,
            "longitude": longitude,
            "name": name,
            "address": address
        }
    }

    r = requests.post(url=API_ENDPOINT, headers=headers, json=data)
    if r.status_code > 299:
        raise Exception("Whatsapp Request Location Failed")
    return r.json()


def send_link(to: str, text: str, url: str, display_text: str):
    API_ENDPOINT = f"{WHATSAPP_API_ENDPOINT}/messages"

    data = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to,
        "type": "interactive",
        "interactive": {
            "type": "cta_url",
            "body": {
                "text": text
            },
            "footer": {
                "text": "Humanitarian Engineering AUB."
            },
            "action": {
                "name": "cta_url",
                "parameters": {
                    "display_text": "Click to chat",
                    "url": url
                }
            }
        }
    }

    r = requests.post(url=API_ENDPOINT, headers=headers, json=data)
    if r.status_code > 299:
        raise Exception("Whatsapp Request Location Failed")
    return r.json()
