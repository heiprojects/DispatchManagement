import setup_django
from typing import List
from logger import logger
from datetime import datetime
from app.models import Agent, Schedule

#ADD CHECKING AGENT STATUS FILTERING BEFORE GETTING POTENTIAL CANDIDATES
def get_agents_on_schedule(schedule_datetime: datetime) -> List[Agent]:
    # Extract day of the week and time from the datetime
    day_of_week = schedule_datetime.strftime('%A').capitalize()
    schedule_time = schedule_datetime.time()

    # Find schedules that match the given datetime
    schedules = Schedule.objects.filter(
        day_of_week__name=day_of_week,
        start_time__lte=schedule_time,
        end_time__gte=schedule_time,
    )

    # Extract unique agents from the schedules
    agents = [Schedule.agent for Schedule in schedules]

    # Return the list of agents
    return agents

#ADD CHECKING AGENT STATUS FILTERING BEFORE GETTING POTENTIAL CANDIDATES
def get_agents_without_schedule() -> List[Agent]:
    # Find agents who do not have any schedules
    agents_without_schedule = Agent.objects.filter(
        is_active=True
    ).exclude(
        id__in=Schedule.objects.values_list('agent_id', flat=True)
    )

    return list(agents_without_schedule)

#ADD CHECKING AGENT STATUS FILTERING BEFORE GETTING POTENTIAL CANDIDATES
def get_all_agents() -> List[Agent]:
    all_agents = Agent.objects.all()
    return list(all_agents)