from swarmauri_runcheckpoint_default import RunCheckpoint

item = RunCheckpoint("run", 0, "pending")
saved = item.revised(revision=1, payload="ready")
assert saved.revision == 1 and item.revision == 0
assert saved.to_payload() == {
    "run_id": "run",
    "revision": 1,
    "payload": "ready",
}
