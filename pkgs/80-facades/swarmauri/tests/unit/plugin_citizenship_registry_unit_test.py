import pytest

from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.fixture(autouse=True)
def restore_registry():
    """Restore plugin registries after each test."""
    first = PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY.copy()
    second = PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY.copy()
    third = PluginCitizenshipRegistry.THIRD_CLASS_REGISTRY.copy()
    yield
    PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY = first
    PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY = second
    PluginCitizenshipRegistry.THIRD_CLASS_REGISTRY = third


@pytest.mark.unit
def test_add_and_remove_entry():
    PluginCitizenshipRegistry.add_to_registry(
        "first", "swarmauri.agents.TestAgent", "tests.test_module.TestAgent"
    )
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            "swarmauri.agents.TestAgent"
        ]
        == "tests.test_module.TestAgent"
    )

    PluginCitizenshipRegistry.remove_from_registry(
        "first", "swarmauri.agents.TestAgent"
    )
    assert (
        "swarmauri.agents.TestAgent"
        not in PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY
    )


@pytest.mark.unit
def test_add_duplicate_entry_noop():
    PluginCitizenshipRegistry.add_to_registry(
        "third", "swarmauri.plugins.sample", "math"
    )
    # Duplicate addition should be ignored without raising an error
    PluginCitizenshipRegistry.add_to_registry(
        "third", "swarmauri.plugins.sample", "math"
    )
    assert (
        PluginCitizenshipRegistry.THIRD_CLASS_REGISTRY[
            "swarmauri.plugins.sample"
        ]
        == "math"
    )


@pytest.mark.unit
def test_compacting_agent_is_first_class():
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            "swarmauri.agents.CompactingAgent"
        ]
        == "swarmauri_agent_compacting.CompactingAgent"
    )


@pytest.mark.unit
def test_compacting_conversation_is_first_class():
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            "swarmauri.conversations.CompactingConversation"
        ]
        == "swarmauri_conversation_compacting.CompactingConversation"
    )


@pytest.mark.unit
def test_s3_over_sftp_storage_adapter_is_first_class():
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            "swarmauri.storage_adapters.S3OverSftpStorageAdapter"
        ]
        == "swarmauri_storage_s3_over_sftp.S3OverSftpStorageAdapter"
    )


@pytest.mark.unit
def test_dummy_skills_are_first_class():
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            "swarmauri.skills.DummyFileSystemSkill"
        ]
        == "swarmauri_skill_dummy_filesystem.DummyFileSystemSkill"
    )
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            "swarmauri.skills.DummyLocalSkill"
        ]
        == "swarmauri_skill_dummy_local.DummyLocalSkill"
    )


@pytest.mark.unit
def test_skill_execution_tool_is_first_class():
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            "swarmauri.tools.SkillExecutionTool"
        ]
        == "swarmauri_tool_skill_execution.SkillExecutionTool"
    )


@pytest.mark.unit
def test_update_and_delete_entry():
    PluginCitizenshipRegistry.add_to_registry(
        "second", "swarmauri.chains.TestChain", "pkg.Chain"
    )
    PluginCitizenshipRegistry.update_entry(
        "second", "swarmauri.chains.TestChain", "pkg.NewChain"
    )
    assert (
        PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[
            "swarmauri.chains.TestChain"
        ]
        == "pkg.NewChain"
    )

    PluginCitizenshipRegistry.delete_entry(
        "second", "swarmauri.chains.TestChain"
    )
    assert (
        "swarmauri.chains.TestChain"
        not in PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY
    )


@pytest.mark.unit
def test_query_tools_are_second_class():
    assert PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[
        "swarmauri.tools.QueryImageVectorStoreTool"
    ] == ("swarmauri_tool_queryimagevectorstore.QueryImageVectorStoreTool")
    assert (
        PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[
            "swarmauri.tools.QueryKnowledgeBaseTool"
        ]
        == "swarmauri_tool_queryknowledgebase.QueryKnowledgeBaseTool"
    )


def test_sqlite_run_store_has_first_class_citizenship():
    from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry

    assert PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
        "swarmauri.run_stores.SqliteRunStore"
    ] == ("swarmauri_runstore_sqlite.SqliteRunStore")


@pytest.mark.unit
@pytest.mark.parametrize(
    ("namespace", "component"),
    [
        ("agents", "WimseResearchAgent"),
        ("tools", "WimseFileTool"),
    ],
)
def test_wimse_research_components_are_second_class(namespace, component):
    assert (
        PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[
            f"swarmauri.{namespace}.{component}"
        ]
        == f"swarmauri_agent_wimse.{component}"
    )


@pytest.mark.unit
@pytest.mark.parametrize("model", ["BoundedLlamaModel", "QwenCoderModel"])
def test_bounded_models_are_community_providers(model):
    registry = PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY
    package = model.removesuffix("Model").lower()
    assert registry[f"swarmauri.models.{model}"] == (
        f"swarmauri_model_{package}.{model}"
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "namespace,name,package",
    [
        ("tools", "SignImageTool", "swarmauri_tool_signimage"),
        ("tools", "VerifyImageTool", "swarmauri_tool_verifyimage"),
        (
            "skills",
            "ImageVerificationSkill",
            "swarmauri_skill_image_verification",
        ),
    ],
)
def test_image_component_citizenship(namespace, name, package):
    key = f"swarmauri.{namespace}.{name}"
    registry = PluginCitizenshipRegistry
    first = registry.FIRST_CLASS_REGISTRY
    second = registry.SECOND_CLASS_REGISTRY
    expected, other = (
        (second, first) if namespace == "tools" else (first, second)
    )
    assert expected[key] == f"{package}.{name}"
    assert key not in other
    assert key not in registry.THIRD_CLASS_REGISTRY


@pytest.mark.unit
@pytest.mark.parametrize(
    "key, target, expected",
    [
        (
            "swarmauri.agents.ImageSkillAgent",
            "swarmauri_agent_image_skill.ImageSkillAgent",
            "second",
        ),
        (
            "swarmauri.agents.ImageToolAgent",
            "swarmauri_agent_image_tool.ImageToolAgent",
            "second",
        ),
        (
            "swarmauri.toolkits.ImageToolkit",
            "swarmauri_toolkit_image.ImageToolkit",
            "second",
        ),
        (
            "swarmauri.toolkits.ReviewToolkit",
            "swarmauri_toolkit_review.ReviewToolkit",
            "second",
        ),
        (
            "swarmauri.tools.GenerateImageTool",
            "swarmauri_tool_generateimage.GenerateImageTool",
            "second",
        ),
        (
            "swarmauri.tools.InspectContentTool",
            "swarmauri_tool_inspectcontent.InspectContentTool",
            "first",
        ),
        (
            "swarmauri.tools.SignContentTool",
            "swarmauri_tool_signcontent.SignContentTool",
            "first",
        ),
        (
            "swarmauri.tools.VerifyContentTool",
            "swarmauri_tool_verifycontent.VerifyContentTool",
            "first",
        ),
    ],
)
def test_component_citizenship(key, target, expected):
    registries = {
        "first": PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY,
        "second": PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY,
        "third": PluginCitizenshipRegistry.THIRD_CLASS_REGISTRY,
    }
    assert {
        level: entries[key]
        for level, entries in registries.items()
        if key in entries
    } == {expected: target}


@pytest.mark.unit
@pytest.mark.parametrize("component", ["MatplotlibTool", "MatplotlibCsvTool"])
def test_matplotlib_tools_are_second_class(component):
    key = f"swarmauri.tools.{component}"
    assert key not in PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY
    assert PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[key] == (
        f"swarmauri_tool_matplotlib.{component}"
    )
