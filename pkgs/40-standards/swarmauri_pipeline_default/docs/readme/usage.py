from inspect import signature

from swarmauri_pipeline_default import Pipeline

print(signature(Pipeline.execute))
