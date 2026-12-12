# Python support

The SDK workspace and all Python packages in `index.toml` target Python 3.11,
3.12, 3.13, 3.14 and 3.15. Set `requires-python = ">=3.11,<3.16"` in each
manifest and include one Python classifier for each minor release.

Run `python scripts/verify_python_support.py` with `packaging` installed to
check the workspace and package declarations. Run `uv run scripts/run_all_tests.py`
for isolated package checks across all five interpreters. To narrow the run,
pass `--packages swarmauri_storage_floo` or `--python 3.15`.

The PR workflow tests changed packages on all five versions. A successful
metadata check alone does not establish runtime compatibility. Native extensions,
optional dependencies and provider integrations can need additional setup.
See the [compatibility guide](../scripts/COMPATIBILITY.md) for Windows Gensim
builds and the Chroma server requirement on Python 3.15.
Existing distributions on PyPI retain the metadata they were published with.

## Historical corrective releases


The nine composable execution packages move from 0.1.0 to 0.1.1. Their HTTPX transport
dependency moves from 0.1.0.dev4 to 0.1.0.dev6. The compositions require the corrected
dependency versions so Python 3.13 and 3.14 can resolve the complete dependency chain.
Publish HTTPX first, followed by the seven factors, documentassistant, then delegatedresearch.

The audit also corrects Python constraints in 52 other packages and missing
classifiers elsewhere. These source changes take effect on PyPI when those packages
receive subsequent releases; existing PyPI artifacts and metadata are immutable.
