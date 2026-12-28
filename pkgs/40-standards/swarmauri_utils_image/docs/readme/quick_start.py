from PIL import Image
from swarmauri_utils_image.in_memory_img_to_base64 import (
    in_memory_img_to_base64,
)

image = Image.new("RGB", (2, 2), "red")
encoded = in_memory_img_to_base64(image)
print(encoded[:8])
