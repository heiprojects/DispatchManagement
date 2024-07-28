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

def get_agents_from_phone(wa_id:str):
    return Agent.objects.get(phone=wa_id)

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


