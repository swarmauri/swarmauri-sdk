"""The toolkit accepts host catalogs and preserves resource restrictions."""

from types import SimpleNamespace

import pytest
from swarmauri_core.skills import ISkillCatalog
from swarmauri_toolkit_skillset import SkillCatalog, SkillsetToolkit


class HostCatalog(ISkillCatalog):
    def __init__(self):
        self.skills = {}
        self.active = {}

    def activate(self, name):
        return self.skills[name]

    def read(self, name, path):
        raise KeyError(path)


@pytest.mark.unit
def test_host_catalog_is_shared_by_all_tools():
    catalog = HostCatalog()
    toolkit = SkillsetToolkit(catalog=catalog)
    assert len(toolkit.tools) == 4
    assert all(tool.catalog is catalog for tool in toolkit.tools.values())


@pytest.mark.unit
def test_only_declared_resources_and_approved_factories():
    skill = SimpleNamespace(
        name="test",
        allowed_tools=["approved", "missing"],
        references=["guide"],
        assets=[],
        scripts=[],
        read_resource=lambda path: path.encode(),
    )
    with pytest.raises(ValueError, match="Duplicate"):
        SkillCatalog([skill, skill])
    catalog = SkillCatalog(
        [skill],
        factories={"approved": lambda: SimpleNamespace(name="approved")},
    )
    assert catalog.activate("test") is skill
    assert list(catalog.active) == ["approved"]
    assert catalog.read("test", "guide") == b"guide"
    with pytest.raises(ValueError, match="not declared"):
        catalog.read("test", "private")
