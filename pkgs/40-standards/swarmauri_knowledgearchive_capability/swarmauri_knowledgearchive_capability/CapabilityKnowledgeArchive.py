from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.knowledge_archives.KnowledgeArchiveBase import (
    KnowledgeArchiveBase,
)
from copy import deepcopy
from pydantic import PrivateAttr
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    gaps,
)


@ComponentBase.register_type(
    KnowledgeArchiveBase, "CapabilityKnowledgeArchive"
)
class CapabilityKnowledgeArchive(KnowledgeArchiveBase):
    """Track demonstrated capabilities and their source revisions."""

    type: Literal["CapabilityKnowledgeArchive"] = "CapabilityKnowledgeArchive"
    _rows: dict = PrivateAttr(default_factory=dict)

    def snapshot(self):
        return deepcopy(self._rows)

    def record(self, identity, observation):
        if (
            not isinstance(identity, str)
            or not identity.strip()
            or identity in self._rows
        ):
            raise ValueError("Expected a new identity")
        aligned([*self._rows.values(), observation])
        self._rows[identity] = dict(observation)

    def gaps(self):
        return gaps(self._rows.values())

    def provenance(self, key):
        return tuple(i for i, r in self._rows.items() if r[key] is True)
