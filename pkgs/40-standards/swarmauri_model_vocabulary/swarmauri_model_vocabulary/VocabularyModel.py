from swarmauri_core.models.IEmbeddingModel import IEmbeddingRequest
from swarmauri_core.models.IEmbeddingModel import IEmbeddingResult
from swarmauri_modelcapabilities_default import ModelCapabilities
from pydantic import Field
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.ModelBase import ModelBase
from collections import Counter
from pydantic import field_validator
from swarmauri_core.models.IEmbeddingModel import IEmbeddingModel
from swarmauri_modelrecords_default import EmbeddingResult


@ComponentBase.register_type(ModelBase, "VocabularyModel")
class VocabularyModel(ModelBase, IEmbeddingModel):
    """Embed a batch as case-sensitive whitespace token counts in
    fixed vocabulary order."""

    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)

    type: Literal["VocabularyModel"] = "VocabularyModel"
    vocabulary: tuple[str, ...]

    @field_validator("vocabulary")
    @classmethod
    def validate_vocabulary(cls, words):
        if (
            not words
            or len(set(words)) != len(words)
            or any(word.split() != [word] for word in words)
        ):
            raise ValueError("Require distinct single tokens")
        return words

    def embed(self, request: IEmbeddingRequest) -> IEmbeddingResult:
        rows = []
        for text in request.texts:
            counts = Counter(text.split())
            rows.append(tuple(float(counts[word]) for word in self.vocabulary))
        return EmbeddingResult(tuple(rows))
