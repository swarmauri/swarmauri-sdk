from typing import Literal
from pydantic import Field
from swarmauri_core.knowledge_archives import IKnowledgeArchive
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class KnowledgeArchiveBase(IKnowledgeArchive, ComponentBase):
    resource: str = Field(
        default=ResourceTypes.KNOWLEDGEARCHIVE.value, frozen=True
    )
    type: Literal["KnowledgeArchiveBase"] = "KnowledgeArchiveBase"
