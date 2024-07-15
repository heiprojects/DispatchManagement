# tasks.py
from celery import shared_task
import celery
from logger import logger


class RetryTask(celery.Task):
    autoretry_for = (Exception,)
    max_retries = 3
    retry_backoff = 5
    retry_jitter = False


@shared_task(bind=True, base=RetryTask)
def schedule_whatsapp_initial_trigger(self: celery.Task, jsonPayload: dict):
    try:
        #function from outside app directory
        None
    except Exception as e:
        if self.request.retries == self.max_retries:
            logger.critical(
                f"Max retries reached for job `schedule_whatsapp_initial_trigger` with params: [{jsonPayload}], will stop retrying.")
        else:
            logger.error(
                f"Did catch retry for exception {e} {self.request.retries}/{self.max_retries} in job: `schedule_whatsapp_initial_trigger`")
        raise e