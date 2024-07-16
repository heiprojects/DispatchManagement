from django.db import models
from .event import Event
from .agent import Agent
from whatsapp.models import MessageCode


class AgentEventMessageCode(models.Model):
    id = models.AutoField(primary_key=True)
    event = models.ForeignKey(Event, on_delete=models.PROTECT, null=False)
    agent = models.ForeignKey(Agent, on_delete=models.PROTECT, null=False)
    message_code = models.ForeignKey(MessageCode, on_delete=models.PROTECT, null=False)
