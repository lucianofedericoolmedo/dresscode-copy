from backend.core.models import Item


def test_create_item_signal(db):
    Item.objects.create(description="Brown shorts")
