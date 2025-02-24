from django.db import transaction

from backend.core.tests.factories import ItemFactory


def test_create_item_signal(transactional_db, user):
    # Create the item in a transaction block
    with transaction.atomic():
        item = ItemFactory(description="Brown shorts", user=user)

    # Explicitly commit the transaction to trigger `on_commit()`
    transaction.commit()
    # Refresh the item to check task results
    item.refresh_from_db()
    assert item.celery_task_uuid is not None
