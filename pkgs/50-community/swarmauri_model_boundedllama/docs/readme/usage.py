from pathlib import Path
import sys
from swarmauri_model_boundedllama import BoundedLlamaModel
from swarmauri_core.models.ITextGenerationModel import GenerationRequest

request = GenerationRequest("Write a Python identity function.", max_tokens=64)
if len(sys.argv) == 2:
    model = BoundedLlamaModel(checkpoint=Path(sys.argv[1]))
    result = model.generate(request)
    print(result.input_tokens, result.output_tokens)
else:
    print("Pass a local checkpoint directory")
