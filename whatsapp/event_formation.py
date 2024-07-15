#Use DataStore for EventFormation Algorithm
from data_store import get_agents_on_schedule,get_agents_without_schedule
from datetime import datetime
from enum import Enum
from typing import List, Tuple
from app.models import Agent

class Roles(Enum):
    NURSE = 'nurse'
    DRIVER = 'driver'
    DISPATCHER = 'dispatcher'
    DISPATCHER_DRIVER = 'dispatcher_driver'

def potential_candidates(schedule_datetime: datetime) -> Tuple[List[Agent], List[Agent], List[Agent], List[Agent]]:
    # Retrieve agents based on schedule
    on_schedule = get_agents_on_schedule(schedule_datetime)
    non_schedule = get_agents_without_schedule()

    # Separate the agents based on roles
    drivers_on_schedule = [agent for agent in on_schedule if agent.role.role in [Roles.DRIVER.value, Roles.DISPATCHER_DRIVER.value]]
    dispatchers_on_schedule = [agent for agent in on_schedule if agent.role.role == Roles.DISPATCHER.value]

    drivers_non_schedule = [agent for agent in non_schedule if agent.role.role in [Roles.DRIVER.value, Roles.DISPATCHER_DRIVER.value]]
    dispatchers_non_schedule = [agent for agent in non_schedule if agent.role.role == Roles.DISPATCHER.value]

    #add filter to only limit on_schedule candidates if available or add non_schedule when schedule is not available

    return drivers_on_schedule,dispatchers_on_schedule,drivers_non_schedule,dispatchers_non_schedule


# Call the function and unpack the results
schedule_datetime = datetime.now()
drivers_on_schedule, dispatchers_on_schedule, drivers_non_schedule, dispatchers_non_schedule = potential_candidates(schedule_datetime)

# Initialize variables for output
drivers_available = len(drivers_on_schedule) > 0
dispatchers_available = len(dispatchers_on_schedule) > 0

# Handle driver output
if drivers_available:
    driver_status = "Driver on schedule is available"
    on_schedule_driver_names = ', '.join([driver.name for driver in drivers_on_schedule])
else:
    driver_status = "Driver on schedule is not available"
    non_schedule_driver_names = ', '.join([driver.name for driver in drivers_non_schedule])

# Handle dispatcher output
if dispatchers_available:
    dispatcher_status = "Dispatcher on schedule is available"
    on_schedule_dispatcher_names = ', '.join([dispatcher.name for dispatcher in dispatchers_on_schedule])
else:
    dispatcher_status = "Dispatcher on schedule is not available"
    non_schedule_dispatcher_names = ', '.join([dispatcher.name for dispatcher in dispatchers_non_schedule])

# Formulate the final output string
output_string = f"{driver_status}\n"
if drivers_available:
    output_string += f"Names: {on_schedule_driver_names}\n"
else:
    output_string += f"Potential non-schedule drivers: {non_schedule_driver_names}\n"

output_string += f"{dispatcher_status}\n"
if dispatchers_available:
    output_string += f"Names: {on_schedule_dispatcher_names}"
else:
    output_string += f"Potential non-schedule dispatchers: {non_schedule_dispatcher_names}"

print(output_string)
