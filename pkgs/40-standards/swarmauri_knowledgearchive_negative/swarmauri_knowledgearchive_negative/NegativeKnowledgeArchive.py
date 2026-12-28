from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.knowledge_archives.KnowledgeArchiveBase import (
    KnowledgeArchiveBase,
)
from pydantic import Field, PrivateAttr


@ComponentBase.register_type(KnowledgeArchiveBase, "NegativeKnowledgeArchive")
class NegativeKnowledgeArchive(KnowledgeArchiveBase):
    """Record failed candidates under a fixed parent, policy and
    case digest."""

    type: Literal["NegativeKnowledgeArchive"] = "NegativeKnowledgeArchive"
    scope: str = Field(min_length=1, frozen=True)
    _failures: dict = PrivateAttr(default_factory=dict)

    def record(self, identity, observation):
        if (
            not isinstance(identity, str)
            or not identity.strip()
            or identity in self._failures
            or not isinstance(observation, str)
            or not observation.strip()
        ):
            raise ValueError("Expected a new candidate and failure reason")
        self._failures[identity] = observation

    def excludes(self, identity, scope):
        return scope == self.scope and identity in self._failures

    def snapshot(self):
        return {self.scope: self._failures.copy()}
