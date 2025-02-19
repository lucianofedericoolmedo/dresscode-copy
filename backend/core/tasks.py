import logging

from config import celery_app

from .base_task import BaseItemTask


@celery_app.task(base=BaseItemTask)
def get_image_description(instance_id):
    from backend.core.models import Item

    try:
        item = Item.objects.get(id=instance_id)
        if not item.image:
            logging.warning(f"Item {instance_id} has no image.")
            return

        # Ensure the image exists in storage
        if not default_storage.exists(item.image.name):
            logging.warning(f"Image for item {instance_id} not found in storage.")
            return

        # Validate image using Pillow
        with default_storage.open(item.image.name, "rb") as image_file:
            try:
                img = Image.open(image_file)
                img.verify()  # Check if it's a valid image
            except Exception as e:
                logging.warning(f"Invalid image for item {instance_id}: {e}")
                return

        # Send image to AI model (your implementation here)
        # response = send_to_ai_model(item.image.url)

        logging.info(f"Successfully processed image for item {instance_id}")

    except Item.DoesNotExist:
        logging.warning(f"Item {instance_id} not found.")
