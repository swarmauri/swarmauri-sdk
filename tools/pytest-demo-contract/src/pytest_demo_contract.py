"""Check the standalone project contract once per demo's pytest session."""

import tomllib

import pytest


@pytest.fixture(scope="session", autouse=True)
def standalone_demo_contract(pytestconfig):
    directory = pytestconfig.rootpath
    root = directory.parents[2]
    with (root / "index.toml").open("rb") as stream:
        index = tomllib.load(stream)
    packages = {entry["path"]: entry for entry in index["packages"]}
    demo = packages[directory.relative_to(root).as_posix()]
    assert demo["layer"] == "90-demos"
    assert demo["metadata"]["swarmauri"]["workspace"] is False
    assert (directory / "uv.lock").is_file()

    with (directory / "pyproject.toml").open("rb") as stream:
        manifest = tomllib.load(stream)
    assert manifest["project"]["name"] == demo["id"]
    assert manifest["project"]["scripts"]

    layers = [layer["id"] for layer in index["layers"]]
    lower = set(layers[: layers.index("90-demos")])
    for source in manifest["tool"]["uv"]["sources"].values():
        target = (directory / source["path"]).resolve()
        dependency = packages[target.relative_to(root).as_posix()]
        assert dependency["layer"] in lower, dependency["id"]
