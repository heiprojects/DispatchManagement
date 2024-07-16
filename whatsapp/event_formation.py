from data_store import get_agents_on_schedule, get_agents_without_schedule
from datetime import datetime
from enum import Enum
from typing import List, Tuple
from app.models import Agent

class Roles(Enum):
    DRIVER = 'Driver'
    CHW_L = 'CHW_L'
    CHW_A = 'CHW_A'
    CHW_L_D = 'CHW_L_D'
    CHW_A_D = 'CHW_A_D'

def potential_candidates(schedule_datetime: datetime) -> Tuple[List[Agent], List[Agent], List[Agent], List[Agent], List[Agent], List[Agent]]:
    on_schedule = get_agents_on_schedule(schedule_datetime)
    non_schedule = get_agents_without_schedule()

    drivers_on_schedule = [agent for agent in on_schedule if agent.role.role in [Roles.DRIVER.value, Roles.CHW_A_D.value, Roles.CHW_L_D.value]]
    leaders_on_schedule = [agent for agent in on_schedule if agent.role.role in [Roles.CHW_L.value, Roles.CHW_L_D.value]]
    assistants_on_schedule = [agent for agent in on_schedule if agent.role.role in [Roles.CHW_A.value, Roles.CHW_A_D.value]]

    drivers_non_schedule = [agent for agent in non_schedule if agent.role.role in [Roles.DRIVER.value, Roles.CHW_A_D.value, Roles.CHW_L_D.value]]
    leaders_non_schedule = [agent for agent in non_schedule if agent.role.role in [Roles.CHW_L.value, Roles.CHW_L_D.value]]
    assistants_non_schedule = [agent for agent in non_schedule if agent.role.role in [Roles.CHW_A.value, Roles.CHW_A_D.value]]

    return drivers_on_schedule, leaders_on_schedule, assistants_on_schedule, drivers_non_schedule, leaders_non_schedule, assistants_non_schedule

schedule_datetime = datetime.now()
drivers_on_schedule, leaders_on_schedule, assistants_on_schedule, drivers_non_schedule, leaders_non_schedule, assistants_non_schedule = potential_candidates(schedule_datetime)

drivers_available = len(drivers_on_schedule) > 0
leaders_available = len(leaders_on_schedule) > 0
assistants_available = len(assistants_on_schedule) > 0

if drivers_available:
    driver_status = "Driver on schedule is available"
    on_schedule_driver_names = ', '.join([driver.name for driver in drivers_on_schedule])
else:
    driver_status = "Driver on schedule is not available"
    non_schedule_driver_names = ', '.join([driver.name for driver in drivers_non_schedule])

if leaders_available:
    leader_status = "Leader on schedule is available"
    on_schedule_leader_names = ', '.join([leader.name for leader in leaders_on_schedule])
else:
    leader_status = "Leader on schedule is not available"
    non_schedule_leader_names = ', '.join([leader.name for leader in leaders_non_schedule])

if assistants_available:
    assistant_status = "Assistant on schedule is available"
    on_schedule_assistant_names = ', '.join([assistant.name for assistant in assistants_on_schedule])
else:
    assistant_status = "Assistant on schedule is not available"
    non_schedule_assistant_names = ', '.join([assistant.name for assistant in assistants_non_schedule])

output_string = f"{driver_status}\n"
if drivers_available:
    output_string += f"Names: {on_schedule_driver_names}\n"
else:
    output_string += f"Potential non-schedule drivers: {non_schedule_driver_names}\n"

output_string += f"{leader_status}\n"
if leaders_available:
    output_string += f"Names: {on_schedule_leader_names}\n"
else:
    output_string += f"Potential non-schedule leaders: {non_schedule_leader_names}\n"

output_string += f"{assistant_status}\n"
if assistants_available:
    output_string += f"Names: {on_schedule_assistant_names}"
else:
    output_string += f"Potential non-schedule assistants: {non_schedule_assistant_names}"

print(output_string)
