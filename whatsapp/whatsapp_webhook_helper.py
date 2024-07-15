from logger import logger
from whatsapp.whatsapp_api import ReceiveUserInteractionResponse, \
    get_message_type_from_payload, WhatsappWebhookEventType, get_receive_text_payload, get_interaction_response, \
    get_audio
from dataclasses import dataclass, field
from typing import List, Optional
from whatsapp_api import *

@dataclass
class WhatsAppMessage:
    message_type: str
    wa_id: str
    body: Optional[str] = None
    footer: Optional[str] = None
    buttonTitle: Optional[str] = None
    rows: Optional[List[str]] = field(default_factory=list)
    buttons: Optional[List[str]] = field(default_factory=list)
    ids_suffix: Optional[List[str]] = field(default_factory=list)
    button_message: Optional[str] = None
    media: Optional[bytes] = None
    template_name: Optional[str] = None
    language_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    address: Optional[str] = None
    url: Optional[str] = None
    link_display_text: Optional[str] = None


def handle_payload_from_whatsapp(jsonPayload: dict):
    eventType = get_message_type_from_payload(jsonPayload)
    logger.info(f"Did start handling message with type {eventType.value}")
    match eventType:
        case WhatsappWebhookEventType.receivedTextMessage:
            receiveTextPayload = get_receive_text_payload(jsonPayload)
            if receiveTextPayload:
                logger.info(f"Received text message {receiveTextPayload.message} from {receiveTextPayload.wa_id}")
                # handle_whatsapp_user_question(receiveTextPayload.wa_id, receiveTextPayload.message,
                #                               receiveTextPayload.message_id)
        case WhatsappWebhookEventType.receivedVoiceNote:
            receiveAudioPayload = get_audio(jsonPayload)
            if receiveAudioPayload:
                logger.info(
                    f"Received voicenote {receiveAudioPayload.audio_id} from {receiveAudioPayload.wa_id}")
                # handle_whatsapp_user_audio(receiveAudioPayload.wa_id, receiveAudioPayload.audio,
                #                            receiveAudioPayload.message_id)
        case WhatsappWebhookEventType.receivedListReply | WhatsappWebhookEventType.receivedButtonReply:
            interactionResponse = get_interaction_response(jsonPayload)
            if interactionResponse:
                logger.info(
                    f"Received reply response for question {interactionResponse.id} from {interactionResponse.wa_id} with answer {interactionResponse.title}")
                # handle_whatsapp_user_interaction(interactionResponse)

def unified_whatsapp_function(message: WhatsAppMessage):
    if message.message_type == "reply_list":
        return send_whatsapp_reply_list_message(message.wa_id, message.body, message.footer, message.buttonTitle, message.rows)
    elif message.message_type == "buttons":
        return send_whatsapp_buttons_message(message.wa_id, message.body, message.footer, message.buttons, message.ids_suffix, message.button_message)
    elif message.message_type == "audio":
        return send_whatsapp_audio_message(message.wa_id, message.media, message.reply_message_id)
    elif message.message_type == "template":
        return send_whatsapp_template(message.wa_id, message.template_name, message.language_code, message.template_text, message.scheduled_time)
    elif message.message_type == "request_location":
        return request_location(message.wa_id, message.text)
    elif message.message_type == "send_location":
        return send_location(message.wa_id, message.latitude, message.longitude, message.name, message.address)
    elif message.message_type == "link":
        return send_link(message.wa_id, message.text, message.url, message.display_text)
    else:
        raise ValueError(f"Unknown message type: {message.message_type}")

# Example usage
message = WhatsAppMessage(
    message_type="reply_list",
    wa_id="123456789",
    body="Choose an option:",
    footer="Footer text",
    buttonTitle="Select",
    rows=["Option 1", "Option 2"]
)

unified_whatsapp_function(message)
