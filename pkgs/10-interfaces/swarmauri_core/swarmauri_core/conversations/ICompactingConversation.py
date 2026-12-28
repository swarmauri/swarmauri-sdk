from abc import abstractmethod
from .ICompactionPlan import ICompactionPlan as ICompactionPlan


from swarmauri_core.conversations.IConversation import IConversation
from swarmauri_core.messages.IMessage import IMessage


class ICompactingConversation(IConversation):
    @property
    @abstractmethod
    def compaction_trigger_tokens(self) -> int | None:
        """Return the automatic threshold, if enabled."""
        pass

    @abstractmethod
    def plan_compaction(self) -> ICompactionPlan | None:
        """Snapshot the older complete turns eligible for compaction."""
        pass

    @abstractmethod
    def preview_compaction(
        self, plan: ICompactionPlan, summary: str
    ) -> list[IMessage]:
        """Render the proposed context without changing the conversation."""
        pass

    @abstractmethod
    def apply_compaction(self, plan: ICompactionPlan, summary: str) -> bool:
        """Apply a nonempty summary if the plan still matches."""
        pass
