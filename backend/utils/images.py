from django.core.files.storage import default_storage
from django.db.models.fields.files import ImageFieldFile
from PIL import Image


def image_validations(image: ImageFieldFile):
    if not isinstance(image, ImageFieldFile):
        raise Exception("Image must be an instance of ImageFieldFile")

    # Ensure the image exists in storage
    if not default_storage.exists(image.name):
        raise Exception("Image not found in storage")

    # Validate image using Pillow
    with default_storage.open(image.name, "rb") as image_file:
        img = Image.open(image_file)
        img.verify()  # Check if it's a valid image, raises exception
