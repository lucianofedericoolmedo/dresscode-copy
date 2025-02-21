from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import transaction

from backend.core.models import Item


def test_create_item_signal(transactional_db, user):
    image = SimpleUploadedFile("test.jpg", b"content", "image/jpeg")

    # Create the item in a transaction block
    with transaction.atomic():
        item = Item.objects.create(image=image, description="Test", user=user)

    # Explicitly commit the transaction to trigger `on_commit()`
    transaction.commit()
    # Refresh the item to check task results
    item.refresh_from_db()
    assert item.celery_task_uuid is not None
