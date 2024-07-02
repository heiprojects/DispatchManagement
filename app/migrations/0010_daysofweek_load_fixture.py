from django.core.management import call_command
from django.db import migrations
from app.models import DaysOfWeek


def load_fixture(apps, schema_editor):
    call_command('loaddata', 'DaysOfWeek.json')


def unload_fixture(apps, schema_editor):
    DaysOfWeek.objects.all().delete()

class Migration(migrations.Migration):
    dependencies = [
        ("app", "0009_daysofweek_schedule"),
    ]

    operations = [
        migrations.RunPython(load_fixture, unload_fixture)
    ]