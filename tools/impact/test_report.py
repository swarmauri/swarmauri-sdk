"""Guard the boundary between the optional report and required SDK checks."""

import re

import pytest
import yaml

from tools.impact.report import ENGINE, RELEASE, ROOT, main, summary


def workflow(name):
    return yaml.load(
        (ROOT / ".github/workflows" / name).read_text(encoding="utf8"),
        Loader=yaml.BaseLoader,
    )


def test_separate_and_read_only():
    config = workflow("blastimpact.yml")
    assert set(config["on"]) == {"pull_request"}
    assert config["on"]["pull_request"]["branches"] == ["master"]
    jobs = config["jobs"]
    assert set(jobs) == {"trust", "report"}
    assert jobs["trust"]["uses"].endswith("/pr-runner-policy.yml@master")
    assert "head.repo.full_name == github.repository" in jobs["trust"]["if"]
    report = jobs["report"]
    assert report["if"] == "needs.trust.outputs.trusted == 'true'"
    assert report["needs"] == "trust"
    assert report["permissions"] == {"contents": "read"}
    assert report["runs-on"] == "ubuntu-latest"
    assert report["continue-on-error"] == "true"
    for name in ("pr-change-validation.yml", "v0.10.0_validate_changed_files.yaml"):
        assert "blastimpact" not in str(workflow(name)).lower()


def test_pin_and_summary_only_scope():
    steps = workflow("blastimpact.yml")["jobs"]["report"]["steps"]
    assert steps[0]["id"] == "access"
    assert steps[0]["env"] == {"HAS_KEY": "${{ secrets.BLASTIMPACT_READ_KEY != '' }}"}
    assert all(s["if"] == "steps.access.outputs.ready == 'true'" for s in steps[1:3])
    assert steps[2]["id"] == "wrapper"
    assert "test -f sdk/tools/impact/report.py" in steps[2]["run"]
    assert all(s["if"] == "steps.wrapper.outputs.ready == 'true'" for s in steps[3:])
    sdk, analyzer = [
        s["with"] for s in steps if s.get("uses", "").startswith("actions/checkout@")
    ]
    assert sdk["ref"] == "${{ github.event.pull_request.base.sha }}"
    assert sdk["fetch-depth"] == "0"
    assert sdk["persist-credentials"] == analyzer["persist-credentials"] == "false"
    assert re.fullmatch(r"[0-9a-f]{40}", ENGINE)
    assert analyzer["ref"] == ENGINE
    assert "token" not in analyzer
    assert analyzer["ssh-key"] == "${{ secrets.BLASTIMPACT_READ_KEY }}"
    assert "ssh-key" not in sdk
    assert "ssh-strict" not in analyzer or analyzer["ssh-strict"] == "true"
    assert analyzer["sparse-checkout"] == "packages/blastimpact"
    assert analyzer["repository"] == "swarmauri/blastimpact"
    assert not any("upload-artifact" in step.get("uses", "") for step in steps)
    assert "python -I -S sdk/tools/impact/report.py" in steps[-1]["run"]
    assert '--summary "$summary"' in steps[-1]["run"]
    assert 'cat "$summary" >> "$GITHUB_STEP_SUMMARY"' in steps[-1]["run"]
    assert "--json" not in steps[-1]["run"]
    assert "secrets" not in str(steps[-1])
    assert "outputs" not in workflow("blastimpact.yml")["jobs"]["report"]


def test_wrong_revision_stops_before_analysis(tmp_path, monkeypatch):
    output = tmp_path / "report.json"
    summary_path = tmp_path / "summary.md"
    monkeypatch.setattr(
        "sys.argv",
        [
            "report.py",
            "--engine",
            str(tmp_path),
            "--base",
            "HEAD^",
            "--head",
            "HEAD",
            "--json",
            str(output),
            "--summary",
            str(summary_path),
        ],
    )
    monkeypatch.setattr("subprocess.check_output", lambda *args, **kwargs: "0" * 40)
    with pytest.raises(SystemExit, match="BlastImpact revision mismatch"):
        main()
    assert not output.exists()
    assert not summary_path.exists()


def test_summary_distinguishes_fallback_and_never_renders_pr_paths():
    data = {
        "base": "1" * 40,
        "head": "2" * 40,
        "direct": ["x"],
        "additional": ["y", "z"],
        "module_only": ["y"],
        "static_candidates": ["x", "y", "z"],
        "packages": list("xyzw"),
        "shared_inputs": ["<img>"],
        "unmodeled_files": [],
        "warnings": {"dynamic import": ["<script>"]},
    }
    message = summary(data)
    assert RELEASE in message and ENGINE[:12] in message
    assert "Static candidates | 3" in message
    assert "Total including fallback | 4" in message
    assert "symbol evidence | 1" in message
    assert "<" not in message
    assert "External metadata | off" in message
    data["scoped_only"] = ["<script>"]
    data["initializer_only"] = ["<script>"]
    data["fallback_roots"] = ["x"]
    data["fallback_pruned"] = ["<script>", "a"]
    data["priority_packages"] = ["x", "y", "w"]
    data["lower_priority"] = {"z": ["<script>"]}
    data["attribute_paths"] = {"x": {}, "y": {}}
    data["possible_attributes"] = {"z": {}}
    data["class_context"] = {"x": {}}
    data["precise_symbols"] = ["x", "y"]
    data["documentation_only"] = ["<script>"]
    data["external_environment"] = {"distributions": 2}
    data["external_paths"] = {
        "<script>": [{"status": "independent"}, {"status": "uncertain"}]
    }
    message = summary(data)
    assert "Scoped import exclusions | 1" in message
    assert "Initializer-only paths | 1" in message
    assert "Fallback roots | 1" in message
    assert "Package paths excluded by module tracing | 2" in message
    assert "Priority packages | 3" in message
    assert "Lower-priority module paths | 1" in message
    assert "specific attribute paths | 1" in message
    assert "possible attribute access | 1" in message
    assert "broad class context | 0" in message
    assert "without class widening | 1" in message
    assert "Documentation-only initializer paths | 1" in message
    assert "Independent external paths | 1" in message
    assert "Exposed or uncertain external paths | 1" in message
    assert "<" not in message
