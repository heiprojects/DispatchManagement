from django.core.management import call_command
from django.db import migrations

from whatsapp.models import InterventionType, Language

def load_fixture(apps, schema_editor):
    call_command('loaddata', 'InterventionType.json')
    call_command('loaddata', 'SupportedLanguages.json')


def unload_fixture(apps, schema_editor):
    InterventionType.objects.all().delete()
    Language.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ("whatsapp", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(load_fixture, unload_fixture)
    ]