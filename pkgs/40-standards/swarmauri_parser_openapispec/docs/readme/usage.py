from inspect import signature

from swarmauri_parser_openapispec import OpenAPISpecParser

print(signature(OpenAPISpecParser.parse))
