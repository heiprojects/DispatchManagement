# tasks.py
from celery import shared_task
import celery
from logger import logger
from whatsapp import whatsapp_webhook_helper as WhatsappHelper


class RetryTask(celery.Task):
    autoretry_for = (Exception,)
    max_retries = 3
    retry_backoff = 5
    retry_jitter = False


@shared_task(bind=True, base=RetryTask)
def schedule_whatsapp_initial_trigger(self: celery.Task, jsonPayload: dict):
    try:
        WhatsappHelper.handle_payload_from_whatsapp(jsonPayload)
    except Exception as e:
        if self.request.retries == self.max_retries:
            logger.critical(
                f"Max retries reached for job `schedule_whatsapp_initial_trigger` with params: [{jsonPayload}], will stop retrying.")
        else:
            logger.error(
                f"Did catch retry for exception {e} {self.request.retries}/{self.max_retries} in job: `schedule_whatsapp_initial_trigger`")
        raise e

@shared_task(bind=True, base=RetryTask)
def schedule_processing_reply_response(self: celery.Task, wa_id: str, button_id: str):
    try:
        WhatsappHelper.send_event_message_code(wa_id=wa_id, button_suffix=button_id)
    except Exception as e:
        if self.request.retries == self.max_retries:
            logger.critical(
                f"Max retries reached for job `process_reply_response` with params [{wa_id}], will stop retrying.")
        else:
            logger.error(
                f"Did catch retry for exception {e} {self.request.retries}/{self.max_retries} in job: `process_chatbot_response`")
        raise e

@shared_task(bind=True, base=RetryTask)
def schedule_processing_demo(self: celery.Task, wa_id: str):
    try:
        WhatsappHelper.send_event_message_code(wa_id=wa_id, button_suffix="wear_gloves")
    except Exception as e:
        if self.request.retries == self.max_retries:
            logger.critical(
                f"Max retries reached for job `process_reply_response` with params [{wa_id}], will stop retrying.")
        else:
            logger.error(
                f"Did catch retry for exception {e} {self.request.retries}/{self.max_retries} in job: `process_chatbot_response`")
        raise e
