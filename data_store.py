import setup_django
from datetime import datetime
from typing import List
from app.models import Agent, Schedule
from app.models import AgentEventMessageCode
from whatsapp.models import MessageCode, MessageCodeRoles, MessageType, MessageButtonFlow, MessageButton, \
    WhatsAppButtonsMessageButtons, WhatsAppButtonsMessage, WhatsAppReplyListMessageButtons, WhatsAppReplyListMessage
from enum import Enum


class MessageTypes(Enum):
    AUDIO = 'audio'
    LINK = 'link'
    MESSAGE_BUTTONS = 'message_buttons'
    MESSAGE_TEXT = 'message_text'
    REPLY_LIST = 'reply_list'
    REQUEST_LOCATION = 'request_location'
    SEND_LOCATION = 'send_location'
    TEMPLATE = 'template'


from datetime import datetime
from typing import List
from app.models import Agent, Schedule


def get_agents_on_schedule(schedule_datetime: datetime) -> List[Agent]:
    day_of_week = schedule_datetime.strftime('%A').capitalize()
    schedule_time = schedule_datetime.time()

    schedules = Schedule.objects.filter(
        day_of_week__name=day_of_week,
        start_time__lte=schedule_time,
        end_time__gte=schedule_time,
    )

    agents = [schedule.agent for schedule in schedules if not schedule.agent.is_busy and schedule.agent.is_active]

    return agents


def get_agents_without_schedule() -> List[Agent]:
    agents_without_schedule = Agent.objects.filter(
        is_active=True,
        is_busy=False
    ).exclude(
        id__in=Schedule.objects.values_list('agent_id', flat=True)
    )

    return list(agents_without_schedule)


def get_all_agents() -> List[Agent]:
    all_agents = Agent.objects.filter(is_active=True, is_busy=False)
    return list(all_agents)


def send_event_message_code(agent_id):
    agent = Agent.objects.get(id=agent_id)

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
            return send_whatsapp_reply_list_message(wa_id=agent.phone,title=title, body=body,footer=footer, buttonTitle=list_title, rowsConfig=rowsConfig)

# print(send_event_message_code(1))
