import logging

from config import celery_app

from .base_task import BaseItemTask


@celery_app.task(base=BaseItemTask)
def get_image_description(instance_id):
    # Send image to AI model (your implementation here)
    # response = send_to_ai_model(item.image.url)
    logging.info(f"Successfully processed image for item {instance_id}")
