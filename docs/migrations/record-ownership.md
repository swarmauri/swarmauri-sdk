# Record ownership in the local 0.12 candidate

Publication is on hold. The [dependency inventory](record-dependencies.csv) covers the 388 runtime declarations referencing the 34 distributions from #6537 at d60383d355. Changes to the impact reporting tooling through c968f320aa do not change those contracts.

## Using the records

| Previous distribution | Import module in swarmauri_standard | Existing contract module | Records |
| --- | --- | --- | --- |
| swarmauri_cryptorecords_default | swarmauri_standard.records.crypto | swarmauri_core.crypto | 7 |
| swarmauri_guardrailrecords_default | swarmauri_standard.records.guardrails | swarmauri_core.guardrails | 8 |
| swarmauri_provenancerecords_default | swarmauri_standard.records.provenance | swarmauri_core.provenance | 6 |
| swarmauri_signingrecords_default | swarmauri_standard.records.signing | swarmauri_core.signing | 3 |

Use a clean virtual environment. Mixing the old distributions with standard can register duplicate factories. Existing core interfaces describe accepted values. Base owns shared behavior and vocabulary. The standard wheel supplies the concrete defaults with their existing discovery groups and names. No new component family is required.

```python
from swarmauri_core.provenance import IArtifact
from swarmauri_standard.records.provenance import Artifact


def describe(value: IArtifact) -> str:
    return value.media_type


assert describe(Artifact(b"example", "text/plain", "test.txt")) == "text/plain"
```

## Dependency decisions

Classify the source by the strongest observed use of an imported name in Python code outside tests, examples, docs and scripts. Direct calls account for 204 declarations, other runtime references for 70, annotation-only uses for 17, and declarations without direct imports for 97. Static use cannot prove a dependency is redundant. Check factory lookups, model validation, registries and auxiliary files before dropping a requirement.

The four migrated distributions account for 115 declarations. Consumers that construct values or bind factories depend on standard. Annotation-only imports use core. A package can still need standard for a different reason, including guardrail discovery through base. OpenBao accepts ICryptoKeyRef and produces ISignature using standard's Signature. The private signing service now uses standard constructors for its 0.12 adapter. Its locked 0.11 build is unchanged. No other use was found in the Python and project files scanned in local sibling Swarmauri repositories. Private installations elsewhere remain unknown.

The remaining 273 declarations stay with their existing providers pending domain review. Migrate model records and capabilities, live configuration, tool steps and experiments next. Recheck the [candidate closure](sdk-0.12-packages.csv) after each change. The service still needs local model capabilities and tool steps.

## Release controls

All seven original GitHub environments exist under the pypi- prefix using normalized distribution names. Keep the four above out of release workflows. Hold swarmauri_experimentrecords_default, swarmauri_modelcapabilities_default and swarmauri_toolstep_default pending migration. Private PyPI publisher state needs an authenticated review before any retirement. No release or access change is included.

Run the standard package's test_record_discovery.py against installed wheels as well as the workspace. It checks 24 unique registrations using the existing base factory. Check all nine affected demo locks and the isolated service pilot before changing the candidate list.
