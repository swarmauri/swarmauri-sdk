from pydantic import BaseModel, ConfigDict, Field
from swarmauri_core.agents.IAgentRetrieve import IAgentRetrieve
from swarmauri_core.documents.IDocument import IDocument


class AgentRetrieveMixin(IAgentRetrieve, BaseModel):
    last_retrieved: list[IDocument] = Field(default_factory=list)
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)

    def get_last_retrieved(self) -> list[IDocument]:
        return self.last_retrieved
