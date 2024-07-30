from logger import logger
from whatsapp.whatsapp_api import ReceiveUserInteractionResponse, \
    get_message_type_from_payload, WhatsappWebhookEventType, get_receive_text_payload, get_interaction_response, \
    get_audio
from dataclasses import dataclass, field
from typing import List, Optional
import whatsapp.tasks as scheduler
from whatsapp.whatsapp_api import *
from data_store import *


# class MessageCodeType(Enum):
#     wear_gloves = "wear_gloves"
#     wear_paper_mask = "wear_paper_mask"
#     scene_safety = "scene_safety"
#     event_type = "event_type"
#     mias = "mias"
#     general_impression = "general_impression"
#     materialprep_trash = "materialprep_trash"
#     materialprep_areas = "materialprep_areas"
#     materialprep_fns = "materialprep_fns"
#     materialprep_gauze = "materialprep_gauze"
#     materialprep_bottles = "materialprep_bottles"
#     dressing_removal = "dressing_removal"
#     wound_assessment_healing = "wound_assessment_healing"
#     wound_assessment_depth = "wound_assessment_depth"
#     wound_status = "wound_status"
#     wound_status_action_ask = "wound_status_action_ask"
#     wound_status_action_insist = "wound_status_action_insist"
#     wound_status_no_action = "wound_status_no_action"
#     bottle_cleaning = "bottle_cleaning"
#     intervention_ended = "intervention_ended"
#     area_cleaning_normal_saline_a1 = "area_cleaning_normal_saline_a1"
#     area_cleaning_iodine_a = "area_cleaning_iodine_a"
#     area_cleaning_normal_saline_a2 = "area_cleaning_normal_saline_a2"
#     area_cleaning_dry = "area_cleaning_dry"
#     wound_cleaning_normal_saline_w1 = "wound_cleaning_normal_saline_w1"
#     wound_cleaning_iodine_w1 = "wound_cleaning_iodine_w1"
#     wound_cleaning_normal_saline_w2 = "wound_cleaning_normal_saline_w2"
#     wound_cleaning_dry = "wound_cleaning_dry"
#     wound_cleaning_wrap = "wound_cleaning_wrap"
#     clean_up_pack_up = "clean_up_pack_up"
#     clean_up_disinfect = "clean_up_disinfect"
#     medicine_application = "medicine_application"


def handle_payload_from_whatsapp(jsonPayload: dict):
    eventType = get_message_type_from_payload(jsonPayload)
    logger.info(f"Did start handling message with type {eventType.value}")
    match eventType:
        case WhatsappWebhookEventType.receivedTextMessage:
            receiveTextPayload = get_receive_text_payload(jsonPayload)
            if receiveTextPayload:
                logger.info(f"Received text message {receiveTextPayload.message} from {receiveTextPayload.wa_id}")
                # scheduler.schedule_processing_reply_response.delay(receiveTextPayload.wa_id)
                #SCHEDULE AI AGENT ASSISTANT WITH HISTORY
        case WhatsappWebhookEventType.receivedVoiceNote:
            receiveAudioPayload = get_audio(jsonPayload)
            if receiveAudioPayload:
                logger.info(
                    f"Received voicenote {receiveAudioPayload.audio_id} from {receiveAudioPayload.wa_id}")
                #SCHEDULE AUDIO AI AGENT ASSISTANT WITH HISTORY
        case WhatsappWebhookEventType.receivedListReply | WhatsappWebhookEventType.receivedButtonReply:
            interactionResponse = get_interaction_response(jsonPayload)
            if interactionResponse:
                logger.info(
                    f"Received reply response for question {interactionResponse.id} from {interactionResponse.wa_id} with answer {interactionResponse.title}")
                scheduler.schedule_processing_reply_response.delay(interactionResponse.wa_id, interactionResponse.id)
        case WhatsappWebhookEventType.receivedQuickReplyButton:
            contacts = get_contacts_dictionary_from_payload(jsonPayload)
            if contacts:
                wa_id = contacts.get("wa_id")
                scheduler.schedule_processing_demo.delay(wa_id)


def send_event_message_code(wa_id, button_suffix: str):
    logger.info(f"Handling intervention button {button_suffix}")
    button_message_code = button_suffix.split("-")[0]
    if(button_message_code!="ended"):
        agent = get_agents_from_phone(wa_id)
        agent_id = agent.id
        agent_event_messagecode = AgentEventMessageCode.objects.get(agent=agent_id)
        event_id = agent_event_messagecode.event.id

        message_code = MessageCode.objects.get(code=button_message_code)
        message_type = message_code.message_type.name

        if message_type in [MessageTypes.MESSAGE_BUTTONS.value, MessageTypes.REPLY_LIST.value]:
            footer = message_code.code
            button_flows = message_code.message_code_roles_link.get(
                roles=agent.role.id).message_buttons_flow_link.all()

            if message_type == MessageTypes.MESSAGE_BUTTONS.value:

                buttons_list = []
                for button_flow in button_flows:
                    ids_suffix_id = f"{getattr(button_flow.ids_suffix, 'code', 'ended')}-{button_flow.id}"
                    button_name = button_flow.message_button.name

                    buttons_list.append({
                        "type": "reply",
                        "reply": {
                            "id": f"{ids_suffix_id}-eventID{event_id}",
                            "title": button_name
                        }
                    })

                message = button_flows[0].buttons_message_button_link.first().message
                body = message.body
                title = message.title

                from whatsapp.whatsapp_api import send_whatsapp_buttons_message
                send_whatsapp_buttons_message(wa_id=agent.phone, title=title, message=body, footer=footer,
                                              buttonsConfig=buttons_list)

            elif message_type == MessageTypes.REPLY_LIST.value:

                rowsConfig = []
                for button_flow in button_flows:
                    rowsConfig.append({"id": f"{button_flow.ids_suffix.code}-{button_flow.id}-eventID{event_id}",
                                       "title": button_flow.message_button.name}
                                      )

                message: WhatsAppReplyListMessage = button_flows[0].reply_list_message_button_link.first().message
                body = message.body
                title = message.title
                list_title = message.list_title

                from whatsapp.whatsapp_api import send_whatsapp_reply_list_message
                send_whatsapp_reply_list_message(wa_id=agent.phone, title=title, body=body, footer=footer,
                                                 buttonTitle=list_title, rowsConfig=rowsConfig)


# def send_event_message_code_from_event_status(wa_id, button_suffix=None):
#     agent = get_agents_from_phone(wa_id)
#     agent_id = agent.id
#     agent_event_messagecode = AgentEventMessageCode.objects.get(agent=agent_id)
#     event_id = agent_event_messagecode.event.id
#     message_code = agent_event_messagecode.message_code
#     message_type = message_code.message_type.name
#
#     if message_type in [MessageTypes.MESSAGE_BUTTONS.value, MessageTypes.REPLY_LIST.value]:
#         footer = AgentEventMessageCode.objects.get(agent=agent_id).message_code.code
#         button_flows = AgentEventMessageCode.objects.get(agent=agent_id).message_code.message_code_roles_link.get(
#             roles=agent.role.id).message_buttons_flow_link.all()
#
#         if message_type == MessageTypes.MESSAGE_BUTTONS.value:
#
#             buttons_list = []
#             for button_flow in button_flows:
#                 ids_suffix_id = f"{getattr(button_flow.ids_suffix, 'code', 'ended')}_{button_flow.id}"
#                 button_name = button_flow.message_button.name
#
#                 buttons_list.append({
#                     "type": "reply",
#                     "reply": {
#                         "id": f"{ids_suffix_id}-eventID{event_id}",
#                         "title": button_name
#                     }
#                 })
#
#             message = button_flows[0].buttons_message_button_link.first().message
#             body = message.body
#             title = message.title
#
#             from whatsapp.whatsapp_api import send_whatsapp_buttons_message
#             send_whatsapp_buttons_message(wa_id=agent.phone, title=title, message=body, footer=footer,
#                                           buttonsConfig=buttons_list)
#
#         elif message_type == MessageTypes.REPLY_LIST.value:
#
#             rowsConfig = []
#             for button_flow in button_flows:
#                 rowsConfig.append({"id": f"{button_flow.ids_suffix.code}_{button_flow.id}-eventID{event_id}",
#                                    "title": button_flow.message_button.name}
#                                   )
#
#             message: WhatsAppReplyListMessage = button_flows[0].reply_list_message_button_link.first().message
#             body = message.body
#             title = message.title
#             list_title = message.list_title
#
#             from whatsapp.whatsapp_api import send_whatsapp_reply_list_message
#             send_whatsapp_reply_list_message(wa_id=agent.phone, title=title, body=body, footer=footer,
#                                              buttonTitle=list_title, rowsConfig=rowsConfig)

