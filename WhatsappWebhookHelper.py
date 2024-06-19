from enum import Enum
import json
from dataclasses import dataclass
from Logger import logger
from DataStore import getUser
from WhatsappAPI import ReceiveUserInteractionResponse, \
    get_message_type_from_payload, WhatsappWebhookEventType, get_receive_text_payload, get_interaction_response, \
    send_whatsapp_message, send_whatsapp_audio_message, send_whatsapp_buttons_message, get_audio
from django.utils import timezone
import app.tasks as scheduler
from celery import chain


class QuestionType(Enum):
    language = "language"
    terms = "terms"
    send_voice = "sendVoice"


@dataclass
class userRequest:
    question_id: int
    question: str
    response: str = None

    def to_json(self):
        data = {
            'question_id': self.question_id,
            'question': self.question,
            'response': self.response
        }
        return json.dumps(data)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        return cls(data['question_id'], data['question'], data['response'])

    def __str__(self):
        return f"Question ID: {self.question_id}, Question: {self.question}, Response: {self.response}"


def handle_payload_from_whatsapp(jsonPayload: dict):
    eventType = get_message_type_from_payload(jsonPayload)
    logger.info(f"Did start handling message with type {eventType.value}")
    match eventType:
        case WhatsappWebhookEventType.receivedTextMessage:
            receiveTextPayload = get_receive_text_payload(jsonPayload)
            if receiveTextPayload:
                logger.info(f"Received text message {receiveTextPayload.message} from {receiveTextPayload.wa_id}")
                handle_whatsapp_user_question(receiveTextPayload.wa_id, receiveTextPayload.message,
                                              receiveTextPayload.message_id)
        case WhatsappWebhookEventType.receivedVoiceNote:
            receiveAudioPayload = get_audio(jsonPayload)
            if receiveAudioPayload:
                logger.info(
                    f"Received voicenote {receiveAudioPayload.audio_id} from {receiveAudioPayload.wa_id}")
                handle_whatsapp_user_audio(receiveAudioPayload.wa_id, receiveAudioPayload.audio,
                                           receiveAudioPayload.message_id)
        case WhatsappWebhookEventType.receivedListReply | WhatsappWebhookEventType.receivedButtonReply:
            interactionResponse = get_interaction_response(jsonPayload)
            if interactionResponse:
                logger.info(
                    f"Received reply response for question {interactionResponse.id} from {interactionResponse.wa_id} with answer {interactionResponse.title}")
                handle_whatsapp_user_interaction(interactionResponse)


def get_question_type_from_row_id(rowId: str) -> None | QuestionType:
    for question in QuestionType:
        if rowId.startswith(question.value):
            return question
    return None


def handle_whatsapp_user_question(phone: str, message: str, reply_message_id: str):
    botUser = getUser(phone=phone)
    # question = addUserQuestion(question=message, userId=botUser.id)


def handle_whatsapp_user_audio(wa_id: str, audio: bytes, reply_message_id: str):
    botUser = getUser(phone=wa_id)
    # question = addUserQuestion(question=message, userId=botUser.id)


def handle_whatsapp_user_interaction(interactionResponse: ReceiveUserInteractionResponse):
    botUser = getUser(phone=interactionResponse.wa_id)
