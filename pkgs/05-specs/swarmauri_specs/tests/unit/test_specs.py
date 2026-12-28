import subprocess
import sys
from typing import get_type_hints, is_typeddict

import pytest

from swarmauri_specs import certs, cipher_suites, middlewares, video_lipsync


@pytest.mark.unit
def test_shapes():
    shapes = [
        cls
        for domain in (certs, cipher_suites, middlewares, video_lipsync)
        for cls in vars(domain).values()
        if is_typeddict(cls) and cls.__module__ == domain.__name__
    ]
    assert len(shapes) == 13
    assert all(get_type_hints(shape) for shape in shapes)
    assert cipher_suites.OpSupports.__required_keys__ == {"allowed", "default"}
    assert all(
        not shape.__required_keys__
        for shape in shapes
        if shape is not cipher_suites.OpSupports
    )
    assert (
        get_type_hints(certs.CertExtensionSpec)["subject_alt_name"]
        is certs.AltNameSpec
    )


@pytest.mark.unit
def test_specs_import_without_the_sdk():
    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """import sys
from swarmauri_specs import certs, cipher_suites, middlewares, video_lipsync
blocked = {'swarmauri_core','swarmauri_base','swarmauri_values','pydantic'}
assert not blocked & sys.modules.keys()
""",
        ],
        check=True,
    )
