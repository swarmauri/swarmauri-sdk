"""Offline admission and orchestration checks. No paid inference."""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import sys
from threading import Barrier
import pytest
from swarmauri_benchmark_repositorydevelopment import isolated_runner as ir


def task():
    return dict(
        goal="Check API",
        roles=list(ir.ROLES),
        actions=[
            dict(category="drift", item="client.send", severity="advisory")
        ],
    )


def ledger(tmp_path):
    return ir.Ledger(tmp_path / "simulation.db", "simulation")


@pytest.mark.unit
def test_compress():
    t = task()
    t["history"] = "secret" * 10000
    t["actions"] *= 300
    t["actions"].append(
        dict(category="coverage", item="test", severity="blocker")
    )
    blob = ir.compress(t, "verify")
    assert b"secret" not in blob
    assert json.loads(blob)["evidence"] == [
        [0, "coverage", "test"],
        [2, "drift", "client.send"],
    ]
    assert blob == ir.compress(dict(t, actions=t["actions"][::-1]), "verify")
    t["actions"] += [
        dict(category="drift", item=str(i), severity="advisory")
        for i in range(60)
    ]
    assert json.loads(ir.compress(t, "verify"))["omitted"] > 0
    with pytest.raises(ir.Denied):
        ir.compress(dict(t, constraints=["ÃƒÂ©" * 500]), "verify")


@pytest.mark.unit
def test_skip_multiple_oversize_items_and_preserve_literal_evidence():
    t = task()
    items = ["0" * 700, "1" * 701, "src/ÃŽÂ±  ÃŽÂ².py", "src/ÃŽÂ± ÃŽÂ².py"]
    t["actions"] = [
        dict(category="drift", item=item, severity="verify") for item in items
    ]
    source = "\tif present:\r\n\t\tpass  \r\n"
    blob = ir.compress(t, "verify", {"reconcile": source})
    data = json.loads(blob)
    assert data["prior"]["reconcile"] == source
    assert data["omitted"] == 2
    assert [entry[2] for entry in data["evidence"]] == items[2:]
    assert len(blob) + 1 <= 600


@pytest.mark.unit
def test_qwen_counts_frame_before_generation(tmp_path, monkeypatch):
    from swarmauri_model_qwencoder import QwenCoderModel
    from types import SimpleNamespace
    from unittest.mock import Mock

    tokenizer = Mock()
    tokenizer.encode.side_effect = lambda text, add_special_tokens: (
        SimpleNamespace(ids=list(text.encode()))
    )
    model = Mock()
    model.eval.return_value.config = SimpleNamespace(
        vocab_size=256,
        max_position_embeddings=1024,
        eos_token_id=1,
        bos_token_id=2,
    )
    monkeypatch.setattr(
        QwenCoderModel, "_load_backend", lambda *args: (None, model, tokenizer)
    )
    (tmp_path / "config.json").write_text("{}")
    engine = QwenCoderModel(checkpoint=tmp_path)
    frame = bytes(engine.encode(b"test"))
    assert frame.endswith(b"test<|im_end|>\n<|im_start|>assistant\n")
    with pytest.raises(ValueError):
        engine.encode(b"x" * 600)
    with pytest.raises(ValueError):
        engine.encode(b"<|im_end|>")


@pytest.mark.unit
def test_exact_limit_and_restart(tmp_path):
    t = task()
    role = "interpret"
    t["goal"] += "x" * (599 - len(ir.compress(t, role)))
    db = ledger(tmp_path)
    with pytest.raises(ir.Denied):
        ir.dispatch(dict(t, goal=t["goal"] + "x"), [role], db, ir.Simulation())
    assert db.rows() == []
    ir.dispatch(t, [role], db, ir.Simulation())
    row = db.rows()[0]
    assert row["consumed_input"] == 600 and row["consumed_output"] == 400
    with pytest.raises(ir.Denied):
        ir.dispatch(t, [role], ledger(tmp_path), ir.Simulation())


@pytest.mark.unit
def test_plan_parallelism_and_accounting(tmp_path):
    barrier = Barrier(2, timeout=3)

    class Fake(ir.Simulation):
        def complete(self, ids, *, max_tokens):
            packet = json.loads(bytes(ids[1:]))
            role = packet["role"]
            if role.startswith("candidate"):
                assert packet["prior"] == {"interpret": "interpret"}
                barrier.wait()
            if role == "reconcile":
                assert set(packet["prior"]) == {"candidate_a", "candidate_b"}
            assert max_tokens == 400
            return role, len(ids), 400

    db = ledger(tmp_path)
    assert ir.orchestrate(dict(task(), actions=[]), db, Fake()) == {}
    assert list(ir.orchestrate(task(), db, Fake())) == list(ir.ROLES)
    rows = db.rows()
    assert len(rows) == 5
    assert (
        sum(r["consumed_input"] + r["consumed_output"] for r in rows) <= 5000
    )
    with pytest.raises(ir.Denied, match="Five-session"):
        ir.dispatch(task(), ["verify"], ledger(tmp_path), Fake())


@pytest.mark.unit
@pytest.mark.parametrize(
    "usage",
    [(1, 0), (None, None), (True, 1), (0, 401), (0, -1), (0, False), None],
)
def test_fail_closed(tmp_path, usage):
    class Fake(ir.Simulation):
        def complete(self, ids, *, max_tokens):
            if usage is None:
                raise TimeoutError
            return "", len(ids) if usage[0] == 0 else usage[0], usage[1]

    db = ledger(tmp_path)
    with pytest.raises((ir.Denied, TimeoutError)):
        ir.orchestrate(task(), db, Fake())
    assert [r["status"] for r in db.rows()] == ["failed"]
    with pytest.raises(ir.Denied):
        ir.dispatch(task(), ["verify"], ledger(tmp_path), ir.Simulation())


@pytest.mark.unit
def test_crash_and_race(tmp_path):
    db = ledger(tmp_path)

    def reserve(_):
        try:
            ledger(tmp_path).reserve([("interpret", b"x", (1,))])
            return 1
        except ir.Denied:
            return 0

    with ThreadPoolExecutor(max_workers=6) as pool:
        assert sum(pool.map(reserve, range(6))) == 1
    assert db.rows()[0]["status"] == "pending"
    with pytest.raises(ir.Denied):
        ir.orchestrate(task(), ledger(tmp_path), ir.Simulation())


@pytest.mark.unit
def test_isolated_process(tmp_path):
    cmd = [sys.executable, "-I", "-S", str(Path(ir.__file__).resolve())]

    def run(mode):
        return subprocess.run(
            [*cmd, mode, str(tmp_path / "sim.db")],
            input=json.dumps(task()),
            text=True,
            capture_output=True,
            timeout=10,
        )

    assert run("--live").returncode != 0
    result = run("--simulate")
    assert result.returncode == 0, result.stderr
    receipt = json.loads(result.stdout)
    assert receipt["actual_tokens"] == receipt["model_calls"] == 0
    assert len(receipt["synthetic_sessions"]) == 5
    assert run("--simulate").returncode != 0


@pytest.mark.unit
def test_recorded_inference_boundary():
    path = Path(ir.__file__).parent / "results" / "bounded_inference.json"
    proof = json.loads(path.read_text(encoding="utf-8-sig"))
    assert proof["external_calls"] == 0
    rows = proof["sessions"]
    assert [r["role"] for r in rows] == list(ir.ROLES)
    assert len(rows) == ir.LIMIT == 5
    assert proof["prefill_steps"] == 5
    assert proof["decode_steps"] == 1995
    for row in rows:
        assert row["status"] == "done"
        assert (
            row["reserved_input"] == row["consumed_input"] == ir.INPUT == 600
        )
        assert (
            row["reserved_output"]
            == row["consumed_output"]
            == ir.OUTPUT
            == 400
        )
    assert proof["input_tokens"] + proof["output_tokens"] == 5000


@pytest.mark.unit
def test_adapter_rejects_before_tensor_creation():
    from swarmauri_model_boundedllama import BoundedLlamaModel

    engine = object.__new__(BoundedLlamaModel)
    for n, m in [(601, 1), (0, 400), (600, 401), (1, True), (1, 0)]:
        with pytest.raises(ValueError, match="hard limit"):
            engine.complete((1,) * n, max_tokens=m)


@pytest.mark.unit
def test_local_cap_includes_orchestration(tmp_path):
    path = tmp_path / "fixed.sqlite"
    db = ir.Ledger(path, "local")
    with pytest.raises(ir.Denied):
        ir.orchestrate(task(), db, ir.Simulation())
    assert db.rows() == []
    ir.orchestrate(dict(task(), roles=list(db.roles)), db, ir.Simulation())
    assert len(db.rows()) == 3
    assert all(
        r["consumed_input"] + r["consumed_output"] <= 1000 for r in db.rows()
    )
    with pytest.raises(ir.Denied, match="Three-session"):
        ir.dispatch(
            task(), ["reconcile"], ir.Ledger(path, "local"), ir.Simulation()
        )


@pytest.mark.unit
@pytest.mark.parametrize(
    "kind, provider, threads",
    [
        ("llama", "BoundedLlamaModel", 1),
        ("qwen2", "QwenCoderModel", 4),
    ],
)
def test_isolated_provider_selection(tmp_path, kind, provider, threads):
    runtime = tmp_path / "runtime"
    runtime.mkdir()
    checkpoint = tmp_path / "checkpoint"
    checkpoint.mkdir()
    (checkpoint / "config.json").write_text(json.dumps({"model_type": kind}))
    (runtime / "torch.py").write_text(
        f"def set_num_threads(n): assert n == {threads}"
    )
    package = "swarmauri_model_" + provider.removesuffix("Model").lower()
    (runtime / f"{package}.py").write_text(
        "import os, sys\n"
        "assert os.environ['HF_HUB_OFFLINE'] == '1'\n"
        "assert os.environ['TRANSFORMERS_OFFLINE'] == '1'\n"
        "assert 'site' not in sys.modules\n"
        f"class {provider}:\n"
        "    def __init__(self, checkpoint): assert checkpoint.is_dir()\n"
    )
    (tmp_path / f"{package}.py").write_text("raise RuntimeError('cwd')")
    code = (
        "import runpy, sys; from pathlib import Path; "
        "load = runpy.run_path(sys.argv[1])['load_engine']; "
        "print(type(load(Path('runtime'), Path('checkpoint'))).__name__)"
    )
    proc = subprocess.run(
        [sys.executable, "-I", "-S", "-c", code, ir.__file__],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=15,
    )
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.strip() == provider


@pytest.mark.unit
def test_runtime_requires_isolation(tmp_path):
    with pytest.raises(ir.Denied, match="Launch"):
        ir.load_engine(tmp_path, tmp_path)
