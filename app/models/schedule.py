from django.db import models
from .agent import Agent
from .days_of_week import DaysOfWeek


class Schedule(models.Model):
    agent = models.ForeignKey(Agent, on_delete=models.PROTECT)
    day_of_week = models.ForeignKey(DaysOfWeek, on_delete=models.PROTECT, null=False)
    start_time = models.TimeField()
    end_time = models.TimeField()
