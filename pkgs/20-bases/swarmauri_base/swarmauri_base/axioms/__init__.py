"""Classify mathematical contracts from established properties."""

from swarmauri_core.axioms import CONTRACTS


def supported_contracts(properties: frozenset[str]) -> frozenset[str]:
    """Use only properties proved for this operation and domain."""
    return frozenset(
        code for code, required in CONTRACTS.items() if required <= properties
    )
