from io import BytesIO

import pytest
from django.core.files.storage import default_storage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db.models import ImageField
from django.db.models.fields.files import ImageFieldFile
from PIL import Image

from .images import image_validations



@pytest.mark.skip("Need to revisit this.")
def test_image_validations():
    # Test invalid input (not an instance of ImageField)
    with pytest.raises(Exception, match=r"Image must be an instance of ImageFieldFile"):
        image_validations(None)

    # Test image not found in storage
    # Create a mock ImageField instance with a non-existent file name
    non_existent_image_field = ImageFieldFile()
    non_existent_image_field.name = "non_existent_image.jpg"
    breakpoint()
    with pytest.raises(Exception, match=r"Image not found in storage"):
        image_validations(non_existent_image_field)

    # Test valid image
    # Create a valid image in memory
    valid_image = BytesIO()
    img = Image.new("RGB", (100, 100), "red")
    img.save(valid_image, format="JPEG")
    valid_image.seek(0)

    # Save the image to storage
    image_name = "valid_image.jpg"
    default_storage.save(image_name, SimpleUploadedFile(image_name, valid_image.read()))

    # Create an ImageField instance with the valid image
    valid_image_field = ImageField()
    valid_image_field.name = image_name

    # Test that no exception is raised
    image_validations(valid_image_field)
    # Clean up
    default_storage.delete(image_name)
