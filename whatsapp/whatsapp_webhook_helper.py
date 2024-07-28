from logger import logger
from whatsapp.whatsapp_api import ReceiveUserInteractionResponse, \
    get_message_type_from_payload, WhatsappWebhookEventType, get_receive_text_payload, get_interaction_response, \
    get_audio
from dataclasses import dataclass, field
from typing import List, Optional
import whatsapp.tasks as scheduler
from whatsapp.whatsapp_api import *
from data_store import *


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
                scheduler.schedule_processing_reply_response.delay(interactionResponse.wa_id)

def send_event_message_code(wa_id):
    agent = get_agents_from_phone(wa_id)
    agent_id = agent.id
    message_type = AgentEventMessageCode.objects.get(agent=agent_id).message_code.message_type.name

    if message_type in [MessageTypes.MESSAGE_BUTTONS.value,MessageTypes.REPLY_LIST.value]:
        footer = AgentEventMessageCode.objects.get(agent=agent_id).message_code.code
        button_flows = AgentEventMessageCode.objects.get(agent=agent_id).message_code.message_code_roles_link.get(
            roles=agent.role.id).message_buttons_flow_link.all()

        if message_type == MessageTypes.MESSAGE_BUTTONS.value:

            buttons_list = []
            for button_flow in button_flows:
                ids_suffix_id = f"{getattr(button_flow.ids_suffix, 'code', 'ended')}_{button_flow.id}"
                button_name = button_flow.message_button.name

                buttons_list.append({
                    "type": "reply",
                    "reply": {
                        "id": f"{ids_suffix_id}",
                        "title": button_name
                    }
                })

            message = button_flows[0].buttons_message_button_link.first().message
            body = message.body
            title = message.title

            from whatsapp.whatsapp_api import send_whatsapp_buttons_message
            return send_whatsapp_buttons_message(wa_id=agent.phone, title=title, message=body, footer=footer,
                                                 buttonsConfig=buttons_list)

        elif message_type == MessageTypes.REPLY_LIST.value:

            rowsConfig = []
            for button_flow in button_flows:
                rowsConfig.append({"id": f"{button_flow.ids_suffix.code}_{button_flow.id}",
                                   "title": button_flow.message_button.name}
                                  )

            message: WhatsAppReplyListMessage = button_flows[0].reply_list_message_button_link.first().message
            body = message.body
            title = message.title
            list_title = message.list_title

            from whatsapp.whatsapp_api import send_whatsapp_reply_list_message
            send_whatsapp_reply_list_message(wa_id=agent.phone,title=title, body=body,footer=footer, buttonTitle=list_title, rowsConfig=rowsConfig)
