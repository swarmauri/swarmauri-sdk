from inspect import signature

from swarmauri_imagegen_openai import OpenAIImgGenModel

print(signature(OpenAIImgGenModel.generate_image))
