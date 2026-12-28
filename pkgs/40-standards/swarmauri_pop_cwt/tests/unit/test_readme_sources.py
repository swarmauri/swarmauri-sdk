"""Check the installed SDK and COSE library without the unit-test doubles."""

from pathlib import Path
import subprocess
import sys

import pytest


@pytest.mark.unit
@pytest.mark.parametrize("example", ["quick_start.py", "usage.py"])
def test_readme_example_sources(example):
    source = Path(__file__).resolve().parents[2] / "docs/readme" / example
    subprocess.run([sys.executable, "-I", str(source)], check=True)


@pytest.mark.unit
def test_clean_verifier_and_message_shape():
    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """
import cbor2
from swarmauri_pop_cwt import CwtPoPVerifier
from swarmauri_pop_cwt.cwt import _decode_sign1
from swarmauri_poprecords_default import CnfBinding, PoPVerifyPolicy

verifier = CwtPoPVerifier()
assert type(verifier._load_cnf({"jkt": "abc"})) is CnfBinding
assert type(verifier.policy_factory()) is PoPVerifyPolicy
cases = [(17, [b"", {}, b"", b""]), (18, []), (18, [b"", {}, 1, b""])]
for tag, fields in cases:
    try:
        _decode_sign1(cbor2.dumps(cbor2.CBORTag(tag, fields)))
    except ValueError:
        continue
    raise AssertionError("Invalid Sign1 input was accepted")
""",
        ],
        check=True,
    )
