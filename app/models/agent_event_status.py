from django.db import models
from .event import Event
from .agent_event_status_type import AgentEventStatusType
from .agent import Agent


class AgentEventStatus(models.Model):
    id = models.AutoField(primary_key=True)
    event = models.ForeignKey(Event, on_delete=models.PROTECT, null=False)
    agent = models.ForeignKey(Agent, on_delete=models.PROTECT, null=False)
    agent_status = models.ForeignKey(AgentEventStatusType, on_delete=models.PROTECT, null=False)