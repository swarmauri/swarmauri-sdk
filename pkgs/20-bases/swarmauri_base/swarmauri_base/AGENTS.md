# Authoring swarmauri_base

This guide applies to this directory and every family below it. Follow the
[repository guide](../../../../AGENTS.md) and the
[package placement rules](../../../AGENTS.md) as well. Inspect the actual
inheritance chain and consumers before copying an older class.

## Protect the two roots

- [DynamicBase](DynamicBase.py) owns Pydantic model registration, subtype
  lookup and schema refresh. It sits below both roots. Keep registry machinery
  independent of providers, logger construction and package discovery.
- [ComponentBase](ComponentBase.py) is the identity root for ordinary SDK
  resources. It combines LoggerMixin with shared metadata and serialization.
  An ordinary component must have exactly one ComponentBase in its MRO.
- [ObserveBase](ObserveBase.py) **must never inherit ComponentBase or
  LoggerMixin, directly or indirectly**. ComponentBase must never inherit
  ObserveBase either. Both roots register via `@DynamicBase.register_model()`
  and share [_ComponentMetadata](_component_metadata.py) for identity, service
  fields and codecs. Keep this private parent independent of logger injection.
  Moving it into ComponentBase would break the separation.
- LoggerBase, HandlerBase and FormatterBase implement ILogger, IHandler and
  IFormatter respectively, inherit ObserveBase and register with
  `@ObserveBase.register_model()`. Register their concrete variants under
  the corresponding observer family. Preserve historical wire fields and
  exclusions. Only the logger implementation compiles its runtime logger.
- [LoggerMixin](LoggerMixin.py) injects a configured logger into ordinary
  components. It consumes ILogger and resolves registered logger types lazily.
  Keep it a constraint-only mixin. Eager imports or injecting a default
  logger into the logging hierarchy can cause recursive construction.

## Family bases and variants

1. Find the behavior contract in `swarmauri_core`. Keep contract definitions
   independent of base classes, concrete variants and provider libraries.
   Reuse narrow contracts wherever they fit. Keep portable records in
   `swarmauri_values` and wire dictionary shapes in `swarmauri_specs`.
2. Use `class FamilyBase(IFamily, ComponentBase)` for a new ordinary family.
   Put the interface before ComponentBase. A specialized base may inherit
   both through an existing family base. Verify the effective contract and
   method resolution order. A bare BaseModel lacks component identity.
3. Register the family with `@ComponentBase.register_model()`. Give it a
   stable `resource` from `ResourceTypes` and a unique, literal `type`.
   For example, [ToolBase](tools/ToolBase.py) implements ITool, includes
   GuardrailMixin and uses `ResourceTypes.TOOL.value` and
   `type: Literal["ToolBase"] = "ToolBase"`.
   Match the field annotation to the default. For a `str` field use
   `ResourceTypes.TOOL.value`. For an enum field use `ResourceTypes.TOOL`.
   A raw string default on an enum field can change Python type on reload.
4. Implement shared behavior once. Preserve parameter names, defaults,
   return semantics and sync or async behavior. Mark mandatory provider
   hooks with `@abstractmethod`. A concrete method that only raises
   `NotImplementedError` can leave an incomplete class instantiable.
5. A concrete variant belongs in its implementation package. Inherit the
   family base, implement all required operations and register with
   `@ComponentBase.register_type(FamilyBase, "VariantName")`. Keep the
   class name, registry key and `type: Literal["VariantName"]` aligned.
   DynamicBase supplies a class-name default. Avoid discriminator collisions.
   Retain the family resource when switching variants.
6. Prefer explicit family registration. With `@register_type()` the registry
   infers direct parents and registered ancestors. Verify which namespaces
   receive the subtype, especially with multiple inheritance. Registration
   happens when the class definition runs. Package entry points and facade
   discovery must also be correct for discoverable providers.

## Family mixins

- A family capability mixin implements its narrow core interface and supplies
  reusable fields or behavior. For example, [AgentToolMixin](agents/AgentToolMixin.py)
  implements IAgentToolkit. Use BaseModel when a mixin needs Pydantic fields.
  A pure helper can be a plain class. Private helpers and infrastructure do
  not need artificial provider interfaces.
- Compose the capability with the family base, for example
  `class ToolAgent(AgentToolMixin, AgentConversationMixin, AgentBase)`.
  The host acquires ComponentBase through AgentBase. Do not introduce a
  second identity, resource, discriminator or independent provider namespace
  for a capability. If a specialized mixin already extends a component base,
  inspect its inherited identity before composing it.
- Use `@DynamicBase.register_model(mixin=True)` for a registry-visible
  constraint-only mixin. It owns no subtype entries. Ordinary helper mixins
  need no registration. An intersection tests actual inheritance, so a
  capability need not own a registry entry to participate.
- Verify cooperative initialization and method resolution. A mixin that
  accepts a collaborator, such as LoggerMixin, need not implement the
  collaborator's interface. A mixin that advertises a capability must
  implement its contract or leave explicit abstract hooks for the host.

## Round trips and interchangeable variants

`resource` identifies the family. `type` selects the concrete model during
validation. Two agents can share `resource="Agent"` and have different
configuration fields and discriminators. Matching a resource string alone
does not establish compatibility.

Use the registry-backed annotations on persisted fields, including fields
inside containers. This isolated test fixture illustrates two consumer requirements. It uses
DynamicBase solely as a test envelope for schema refresh. Put production
fields on the actual consuming family.

```python
from swarmauri_base import SubclassIntersection, SubclassUnion
from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.agents.AgentToolMixin import AgentToolMixin


@DynamicBase.register_model()
class AgentSelection(DynamicBase):
    candidates: list[SubclassUnion[AgentBase]]
    selected: SubclassIntersection[AgentBase, AgentToolMixin]
```

- `SubclassUnion[AgentBase]` selects registered subtypes in the AgentBase
  namespace. Use it when any registered agent variant can satisfy the field.
  The base itself is excluded. Use `FullUnion` only when accepting the base
  itself is intentional and valid.
- `SubclassIntersection[AgentBase, AgentToolMixin]` selects **one** registered
  subtype satisfying **every** class constraint. It scans registered subtypes
  across namespaces. It neither combines objects nor accepts an agent solely
  because it defines a similarly named method. With no matches, validation
  rejects the field. Use class constraints that support `issubclass`.
- Import or discover permitted variants before validating saved data. With
  no registered subtypes the union factory can fall back to `Any`. Check
  registration explicitly. Never rely on an empty union to reject input.
  Registry-aware models refresh after late registration. Test that path
  for nested annotations and rebuild independent cached adapters as needed.
- Serialize through the containing model and restore with its validator.
  For each eligible variant, check `type(restored.selected) is type(original.selected)`,
  identity, variant-specific fields and behavior. Swap in a second eligible
  variant without editing the consumer. An ordinary agent without the tool
  capability belongs in candidates only. Reject an unknown discriminator
  once the union is populated. Keep live handles, callbacks and credentials
  out of snapshots. Restoring configuration cannot reopen a session.

## Verification

Run the package checks in the repository guide and exercise affected
providers in isolation. Include JSON and supported YAML and TOML round trips,
late registration, missing capabilities and nested concrete fields. Confirm
that observer instances never receive the component default logger. Check
[registry tests](../tests/unit/test_subclass_intersection.py) and
[root separation tests](../tests/unit/test_component_metadata.py).
Run `scripts/verify_base_runtime.py` in a clean base installation too.
Registration checks alone cannot prove interface conformance.
