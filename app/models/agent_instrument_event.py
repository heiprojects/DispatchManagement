from django.db import models
from .event import Event
from .instrument import Instrument
from .agent import Agent

class AgentInstrumentEvent(models.Model):
    id = models.AutoField(primary_key=True)
    event = models.ForeignKey(Event, on_delete=models.PROTECT, null=False)
    agent = models.ForeignKey(Agent, on_delete=models.PROTECT, null=False)
    instrument = models.ForeignKey(Instrument, on_delete=models.PROTECT, null=False)
