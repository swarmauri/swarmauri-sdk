from license_gate import DependencyPath
import pytest

pytest_plugins = ["pytester"]


def test_policy_accepted_dependency(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        "license_gate._collect_dependency_paths",
        lambda pkg: [DependencyPath(("dummy", "pycparser"), "Custom", "1.0")],
    )
    result = pytester.runpytest(
        "-p",
        "swarmauri_tests_pylicense",
        "--pylicense-package=dummy",
    )
    result.assert_outcomes(passed=1)


def test_policy_accepted_dependency_aggregate(
    pytester: pytest.Pytester, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        "license_gate._collect_dependency_paths",
        lambda pkg: [DependencyPath(("dummy", "numpy"), "Custom", "1.0")],
    )
    result = pytester.runpytest(
        "-p",
        "swarmauri_tests_pylicense",
        "--pylicense-package=dummy",
        "--pylicense-mode=aggregate",
    )
    result.assert_outcomes(passed=1)
