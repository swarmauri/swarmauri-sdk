"""Keep implementation classes out of the interface distribution."""

import ast
import importlib
import inspect
from pathlib import Path
from typing import is_typeddict

import pytest
import swarmauri_core

pytestmark = pytest.mark.unit
ROOT = Path(swarmauri_core.__file__).parent


def test_no_new_concrete_classes_or_upward_imports():
    violations = []
    for path in ROOT.rglob("*.py"):
        relative = path.relative_to(ROOT).with_suffix("")
        module = ("swarmauri_core." + ".".join(relative.parts)).removesuffix(
            ".__init__"
        )
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8-sig"))):
            if isinstance(node, ast.ImportFrom):
                imports = [node.module or ""] if not node.level else []
            elif isinstance(node, ast.Import):
                imports = [alias.name for alias in node.names]
            else:
                imports = []
            for dependency in imports:
                root = dependency.split(".")[0]
                if (
                    root.startswith("swarmauri_") or root == "swarmauri"
                ) and root not in {"swarmauri_core", "swarmauri_typing"}:
                    violations.append(f"{module} imports {dependency}")
            if isinstance(node, ast.ClassDef):
                cls = getattr(importlib.import_module(module), node.name, None)
                if (
                    inspect.isabstract(cls)
                    or getattr(cls, "_is_protocol", False)
                    or is_typeddict(cls)
                ):
                    continue
                violations.append(f"{module}.{node.name}")
    assert not violations, violations


@pytest.mark.parametrize(
    "family, names",
    [
        (
            "billing",
            (
                "BillingRecord",
                "BillingSpec",
                "BillingRef",
                "ProductRef",
                "PriceRef",
                "CheckoutIntentRef",
                "PaymentRef",
                "CustomerRef",
                "PaymentMethodRef",
                "BalanceRef",
                "WebhookEventRef",
                "ProductSpec",
                "PriceSpec",
                "CheckoutRequest",
                "PaymentIntentRequest",
                "SubscriptionItemSpec",
                "SubscriptionSpec",
                "InvoiceLineItemSpec",
                "InvoiceSpec",
                "SplitEntrySpec",
                "SplitSpec",
                "RefundRequest",
                "CustomerSpec",
                "PaymentMethodSpec",
                "PayoutRequest",
                "TransferRequest",
                "ReportRequest",
                "CouponSpec",
                "PromotionSpec",
            ),
        ),
        (
            "crypto",
            (
                "KeySummary",
                "KeyVersionInfo",
                "KeyDescriptor",
                "KeySummaryPage",
                "CryptoKeyRef",
                "AEADCiphertext",
                "WrappedKey",
            ),
        ),
        ("key_providers", ("KeySpec",)),
        ("signing", ("Signature", "SignIntent", "VerifyIntent")),
        ("transports", ("TransportCapabilities",)),
        ("conversations", ("CompactionPlan",)),
        ("geo_stores", ("GeoPoint", "GeoBounds", "GeoRecord", "GeoHit")),
        ("image_gens", ("ImageArtifact",)),
        ("image_stores", ("StoredImage",)),
        (
            "processes",
            (
                "ProcessRequest",
                "ProcessHandle",
                "ProcessEvent",
                "ProcessOutput",
            ),
        ),
        ("tool_llms", ("ProposedToolCall", "ToolStep", "ToolStepResult")),
        ("tools", ("ToolDefinition",)),
        ("mre_crypto", ("RecipientInfo", "MultiRecipientEnvelope")),
        ("pop", ("HttpParts", "CnfBinding", "PoPVerifyPolicy")),
        (
            "guardrails",
            (
                "GuardrailContext",
                "GuardrailResult",
                "AgentGuardrailContext",
                "ToolGuardrailContext",
                "ModelGuardrailContext",
                "ModelProviderGuardrailContext",
                "PipelineGuardrailContext",
                "WorkflowGuardrailContext",
            ),
        ),
        ("permissions", ("Permission", "AuthorizationDecision")),
        (
            "evaluator_results",
            (
                "SubjectRef",
                "EvaluationContext",
                "Expectation",
                "Evidence",
                "EvaluationObservation",
                "Finding",
                "CheckResult",
                "EvaluationResult",
            ),
        ),
        (
            "decisions",
            ("Decision", "DecisionObservation", "PendingInteraction"),
        ),
        (
            "executions",
            ("ExecutionCapabilities", "ExecutionSnapshot", "DriverStep"),
        ),
        ("intents", ("Intent",)),
        (
            "invocations",
            (
                "InvocationContext",
                "EdgeAuthorizationBinding",
                "InvocationRequest",
                "InvocationResult",
            ),
        ),
        ("run_stores", ("RunCheckpoint",)),
        (
            "workflows",
            (
                "NodeDefinition",
                "EdgeDefinition",
                "GraphDefinition",
                "ServiceBinding",
            ),
        ),
        ("tasks", ("TaskRecord",)),
        ("delegation", ("Grant", "DelegatedCredential")),
    ],
)
def test_migrated_record_exports_are_abstract(family, names):
    module = importlib.import_module(f"swarmauri_core.{family}")
    for name in names:
        assert not hasattr(module, name)
        interface = getattr(module, "I" + name)
        assert inspect.isabstract(interface)
        with pytest.raises(TypeError):
            interface()


def test_migrated_interfaces_have_no_implementation_defaults():
    for family in (
        "billing",
        "permissions",
        "tasks",
        "delegation",
        "evaluator_results",
        "decisions",
        "executions",
        "intents",
        "invocations",
        "run_stores",
        "workflows",
        "guards",
        "guardrails",
    ):
        for path in (ROOT / family).glob("I*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    assert "abstractmethod" in [
                        ast.unparse(d) for d in node.decorator_list
                    ], (path, node.name)
                    assert all(
                        isinstance(stmt, ast.Pass)
                        or (
                            isinstance(stmt, ast.Expr)
                            and isinstance(stmt.value, ast.Constant)
                            and (
                                isinstance(stmt.value.value, str)
                                or stmt.value.value is Ellipsis
                            )
                        )
                        for stmt in node.body
                    ), (path, node.name)
                    assert not any(
                        isinstance(default, ast.Call)
                        for default in node.args.defaults
                        + node.args.kw_defaults
                    ), (path, node.name)


def test_old_observation_is_not_exported():
    from swarmauri_core import evaluator_results, decisions

    assert not hasattr(decisions, "Observation")

    assert not hasattr(evaluator_results, "Observation")


@pytest.mark.parametrize(
    "family, names",
    [
        (
            "billing",
            (
                "BillingRecord",
                "BillingSpec",
                "BillingRef",
                "ProductRef",
                "PriceRef",
                "CheckoutIntentRef",
                "PaymentRef",
                "CustomerRef",
                "PaymentMethodRef",
                "BalanceRef",
                "WebhookEventRef",
                "ProductSpec",
                "PriceSpec",
                "CheckoutRequest",
                "PaymentIntentRequest",
                "SubscriptionItemSpec",
                "SubscriptionSpec",
                "InvoiceLineItemSpec",
                "InvoiceSpec",
                "SplitEntrySpec",
                "SplitSpec",
                "RefundRequest",
                "CustomerSpec",
                "PaymentMethodSpec",
                "PayoutRequest",
                "TransferRequest",
                "ReportRequest",
                "CouponSpec",
                "PromotionSpec",
            ),
        ),
        (
            "crypto",
            (
                "KeySummary",
                "KeyVersionInfo",
                "KeyDescriptor",
                "KeySummaryPage",
                "CryptoKeyRef",
                "AEADCiphertext",
                "WrappedKey",
            ),
        ),
        ("key_providers", ("KeySpec",)),
        ("signing", ("Signature", "SignIntent", "VerifyIntent")),
        ("transports", ("TransportCapabilities",)),
        ("conversations", ["CompactionPlan"]),
        ("geo_stores", ["GeoPoint", "GeoBounds", "GeoRecord", "GeoHit"]),
        ("image_gens", ["ImageArtifact"]),
        ("image_stores", ["StoredImage"]),
        (
            "processes",
            [
                "ProcessRequest",
                "ProcessHandle",
                "ProcessEvent",
                "ProcessOutput",
            ],
        ),
        ("tool_llms", ["ProposedToolCall", "ToolStep", "ToolStepResult"]),
        ("tools", ["ToolDefinition"]),
        ("mre_crypto", ["RecipientInfo", "MultiRecipientEnvelope"]),
        ("pop", ["HttpParts", "CnfBinding", "PoPVerifyPolicy"]),
    ],
)
def test_domain_record_contracts_are_behavior_free(family, names):
    for name in names:
        path = ROOT / family / ("I" + name + ".py")
        for node in ast.walk(ast.parse(path.read_text("utf-8"))):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                assert "abstractmethod" in [
                    ast.unparse(d) for d in node.decorator_list
                ]
                assert all(
                    isinstance(stmt, ast.Pass)
                    or (
                        isinstance(stmt, ast.Expr)
                        and isinstance(stmt.value, ast.Constant)
                        and isinstance(stmt.value.value, str)
                    )
                    for stmt in node.body
                )
                assert not any(
                    isinstance(default, ast.Call)
                    for default in node.args.defaults + node.args.kw_defaults
                )


def test_no_dataclasses_in_core():
    from dataclasses import is_dataclass

    violations = []
    for path in ROOT.rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8-sig"))
        module = (
            "swarmauri_core."
            + ".".join(path.relative_to(ROOT).with_suffix("").parts)
        ).removesuffix(".__init__")
        for node in tree.body:
            if isinstance(node, ast.ClassDef) and is_dataclass(
                getattr(importlib.import_module(module), node.name, None)
            ):
                violations.append(f"{module}.{node.name}")
    assert not violations, violations


@pytest.mark.parametrize(
    "module,removed",
    [
        (
            "crypto.types",
            (
                "KeySummary",
                "KeyVersionInfo",
                "KeyDescriptor",
                "Page",
                "KeyRef",
                "AEADCiphertext",
                "WrappedKey",
                "Ciphertext",
                "WrapResult",
                "Signature",
            ),
        ),
        ("keys", ("KeySpec", "KeyRef")),
        ("key_providers", ("KeyRef", "KeySpec")),
        ("signing.types", ("Signature",)),
        ("signing.intent", ("SignIntent", "VerifyIntent")),
        ("transports.capabilities", ("TransportCapabilities",)),
    ],
)
def test_no_legacy_record_aliases(module, removed):
    surface = importlib.import_module("swarmauri_core." + module)
    for name in removed:
        assert not hasattr(surface, name)


def test_no_legacy_billing_markers():
    from importlib.util import find_spec
    from swarmauri_core import billing

    assert find_spec("swarmauri_core.billing.protos") is None
    assert not any(name.endswith("Proto") for name in vars(billing))
    assert all(hasattr(billing, name) for name in billing.__all__)
