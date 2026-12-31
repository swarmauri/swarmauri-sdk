from typing import Literal, Generic, TypeVar
from swarmauri_core.archives.IArchive import IArchive
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

Request = TypeVar("Request")
Response = TypeVar("Response")


class _Component(ComponentBase, Generic[Request, Response]):
    pass


@ComponentBase.register_model()
class ArchiveBase(IArchive[Request, Response], _Component[Request, Response]):
    resource: str = ResourceTypes.ARCHIVE.value
    type: Literal["ArchiveBase"] = "ArchiveBase"  # type: ignore[assignment]
