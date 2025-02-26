import setup_django
from datetime import datetime
from typing import List
from app.models import Agent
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


from typing import List
from app.models import Agent

def get_agents_from_phone(wa_id:str):
    return Agent.objects.get(phone=wa_id)


def get_all_agents() -> List[Agent]:
    all_agents = Agent.objects.filter(is_active=True, is_busy=False)
    return list(all_agents)


