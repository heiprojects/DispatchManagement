from django.core.management import call_command
from django.db import migrations

from app.models import AgentEventStatusType, EventStatusType, Genders, Roles


def load_fixture(apps, schema_editor):
    call_command('loaddata', 'AgentEventStatusType.json')
    call_command('loaddata', 'EventStatusType.json')
    call_command('loaddata', 'Genders.json')
    call_command('loaddata', 'Roles.json')


def unload_fixture(apps, schema_editor):
    AgentEventStatusType.objects.all().delete()
    EventStatusType.objects.all().delete()
    Genders.objects.all().delete()
    Roles.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ("app", "0007_agenteventstatus_agentinstrumentevent"),
    ]

    operations = [
        migrations.RunPython(load_fixture, unload_fixture)
    ]