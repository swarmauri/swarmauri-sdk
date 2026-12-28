from PIL import Image
from swarmauri_utils_image.in_memory_img_to_base64 import (
    in_memory_img_to_base64,
)

from swarmauri_utils_image.base64_to_in_memory_img import (
    base64_to_in_memory_img,
)

image = Image.new("RGB", (2, 2), "red")
encoded = in_memory_img_to_base64(image)

with base64_to_in_memory_img(encoded) as decoded:
    assert decoded.size == (2, 2)
    print(decoded.size)
