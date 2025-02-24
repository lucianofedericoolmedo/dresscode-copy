from pathlib import Path

from factory import Faker, post_generation
from factory.django import DjangoModelFactory, FileField

from backend.core.models import Item


class ItemFactory(DjangoModelFactory):
    class Meta:
        model = Item

    description = Faker("name")
    image = FileField(
        from_path=Path(__file__).parent.parent.parent.parent.parent / "test.jpg"
    )

    @post_generation
    def refresh_post_signals(self, create, *args, **kwargs):
        if not create:
            return

        # Refresh from db so that metadata that is populated from signals is pulled from the db to
        # the instance.
        self.refresh_from_db()
