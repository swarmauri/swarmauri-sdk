from importlib.metadata import entry_points

assert any(
    plugin.name == "swarmauri_tests_lean_proof"
    for plugin in entry_points(group="pytest11")
)
