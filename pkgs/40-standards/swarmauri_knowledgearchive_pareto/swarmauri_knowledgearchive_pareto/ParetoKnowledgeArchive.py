from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.knowledge_archives.KnowledgeArchiveBase import (
    KnowledgeArchiveBase,
)
from copy import deepcopy
from pydantic import PrivateAttr
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    passed,
)


@ComponentBase.register_type(KnowledgeArchiveBase, "ParetoKnowledgeArchive")
class ParetoKnowledgeArchive(KnowledgeArchiveBase):
    """Identify nondominated revisions among complete observations."""

    type: Literal["ParetoKnowledgeArchive"] = "ParetoKnowledgeArchive"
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

    def frontier(self):
        sets = {
            i: passed(r)
            for i, r in self._rows.items()
            if None not in r.values()
        }
        return tuple(
            i for i, s in sets.items() if not any(s < t for t in sets.values())
        )
