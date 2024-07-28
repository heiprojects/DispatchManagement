from __future__ import absolute_import, unicode_literals
import os
from celery import Celery
from server.settings import CELERY_RESULT_BACKEND

# Set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'server.settings')

app = Celery('server')

# Using a Redis broker for Celery
app.config_from_object('django.conf:settings', namespace='CELERY')
app.conf.task_routes = {
    'whatsapp.tasks.schedule_whatsapp_initial_trigger': {'queue': 'DispatchManagement.whatsapp.initiator'},
    'whatsapp.tasks.schedule_processing_*': {'queue': 'DispatchManagement.whatsapp.process'}
}
app.conf.result_backend = CELERY_RESULT_BACKEND
# Load task modules from all registered Django app configs.
app.autodiscover_tasks()
