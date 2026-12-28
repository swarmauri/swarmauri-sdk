from dataclasses import dataclass
from swarmauri_core.pop import IPoPVerifyPolicy


@dataclass(frozen=True)
class RequestContext:
    method: str
    htu: str
    policy: IPoPVerifyPolicy
