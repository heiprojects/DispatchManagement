from django.db import models
from .event import Event
from .event_case_type import EventCaseType


class EventCase(models.Model):
    id = models.AutoField(primary_key=True)
    event = models.ForeignKey(Event, on_delete=models.PROTECT, null=False)
    case = models.ForeignKey(EventCaseType, on_delete=models.PROTECT, null=False)