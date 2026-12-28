# 00-typing layer audit

Keep `swarmauri_typing` and all six public classes. Generic type construction
belongs in layer 00. A caller can use it with ordinary Python classes and a
supplied candidate pool, without installing Pydantic or loading the component
registry. Keep the package free of runtime dependencies.

## Class decisions

| Public class | Responsibility retained in layer 00 |
| --- | --- |
| `Intersection` | Compute the classes shared by the input method resolution orders (MROs) and annotate their union. |
| `IntersectionMetadata` | Preserve the original operands in order. Different inputs can have the same shared ancestors. |
| `IntersectionFactory` | Select candidates satisfying every class constraint. Annotate the union of matches or `Never` for an empty selection. |
| `IntersectionFactoryMetadata` | Store the constraint tuple and match distinct candidates in pool order. |
| `UnionFactory` | Ask a caller-provided resolver for members by string key and build the annotated union. |
| `UnionFactoryMetadata` | Preserve the key and factory label so callers can interpret the annotation later. |

These operations and descriptors have no domain-specific data model or service
contract to move into layers 15 or 10.

## Two directions of intersection

For sibling classes `Left` and `Right` derived from `Root`, and a class
`Both(Left, Right)`, the following operations answer different questions.

- `Intersection[Left, Right]` yields an annotated union of `Root` and `object`.
  Its metadata records `(Left, Right)`. The inclusion of `object` makes this
  unsuitable for enforcing both constraints during validation.
- `IntersectionFactory(lambda: [Left, Right, Both])[Left, Right]` selects
  only `Both`. It evaluates the supplied pool, so an undiscovered class
  cannot appear in the result.

## Registry ownership in layer 20

Keep all three public entry points in `swarmauri_base`. The base layer owns
registration, parent inclusion, discriminators and schema refresh.

| Expression | Registered members |
| --- | --- |
| `SubclassUnion[Model]` | Subtypes registered under Model |
| `FullUnion[Model]` | The registered parent and its subtypes |
| `SubclassIntersection[Model, Vision]` | Registered candidates satisfying both Model and Vision |

The [integration test](../pkgs/20-bases/swarmauri_base/tests/unit/test_subclass_intersection.py)
uses a text model and a camera. Both qualify for the union. Only the camera
qualifies for the intersection. It also verifies that the ancestor operation
retains both operands when only `object` is shared.

## Evidence and open questions

At `5e8c81358b`, only `swarmauri_base` directly declared the dependency among
869 active projects. Static scans found 76 runtime subscriptions to
`SubclassUnion`, 17 to `FullUnion` and none to `SubclassIntersection`.
These counts exclude tests and cannot establish external usage. The distinct
constraint semantics and registration tests justify keeping both subclass APIs.

Empty unions currently fall back to `Any`. A registered parent with no children
can therefore accept a dictionary that fails fresh validation after the first
child registers. Existing instances retain their earlier values. Empty subclass
intersections reject input. Changing this policy or the handling of duplicate
short names requires a separate compatibility review.
