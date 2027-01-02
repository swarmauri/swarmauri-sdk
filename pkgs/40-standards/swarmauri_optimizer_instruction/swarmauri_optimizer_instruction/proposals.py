def propose_edits(incumbent: str, edits, *, operators=None):
    if (
        not isinstance(incumbent, str)
        or not incumbent.strip()
        or isinstance(edits, str)
    ):
        raise ValueError("Expected an instruction and separate edits")
    from swarmauri_base.programs.variation import Candidate, Edit

    if operators is None:
        from swarmauri_mutator_instruction_append import AppendMutator
        from swarmauri_mutator_instruction_prepend import PrependMutator

        operators = (AppendMutator(), PrependMutator())
    operators = tuple(operators)
    result = []
    for edit in edits:
        if not isinstance(edit, str) or not edit.strip():
            raise ValueError("Empty edit")
        request = Edit(Candidate("parent", (incumbent.strip(),)), edit.strip())
        result.extend(
            "\n".join(op.mutate(request).program) for op in operators
        )
    if not result:
        raise ValueError("No edits")
    return tuple(dict.fromkeys(result))


def propose_repairs(
    incumbent, failures, remedies, *, attempted=(), propose=propose_edits
):
    """Try unused repairs for frequent failures first."""
    from collections import Counter

    counts = Counter(failures)
    if not set(counts) <= set(remedies):
        raise ValueError("Missing failure remedy")
    used = set(attempted)
    for key in sorted(counts, key=lambda k: (-counts[k], k)):
        for edit in remedies[key]:
            if edit in used or edit in incumbent:
                continue
            return key, edit, propose(incumbent, [edit])
    return None


def propose_constraints(
    incumbent, evidence, constraints, *, attempted=(), propose=propose_edits
):
    """Rank reusable invariants by task support and severity.

    Each row maps constraint IDs to positive integer severities. Only
    policy text can reach the proposed instructions. Observations never
    supply prompt fragments. Try plain and self-check formulations.
    """
    from collections import Counter

    strength = Counter()
    support = Counter()
    for row in evidence:
        if not isinstance(row, dict):
            raise ValueError("Expected labeled task evidence")
        for label, weight in row.items():
            if (
                label not in constraints
                or type(weight) is not int
                or weight <= 0
            ):
                raise ValueError("Unknown constraint or invalid severity")
            strength[label] += weight
            support[label] += 1
    used = set(attempted)
    ranking = sorted(strength, key=lambda k: (-strength[k], -support[k], k))
    for stage in ("preserve", "verify", "combine"):
        for name in ranking:
            pair = (name,)
            if stage == "combine":
                other = next((k for k in ranking if k != name), None)
                if other is None:
                    continue
                pair = tuple(sorted((name, other)))
            ident = stage + ":" + "+".join(pair)
            if ident in used:
                continue
            rules = [constraints[k] for k in pair]
            if any(not isinstance(r, str) or not r.strip() for r in rules):
                raise ValueError("Constraint text required")
            edit = " ".join(rules)
            if stage == "verify":
                edit = (
                    "Silently compare each clause with the source. "
                    + edit
                    + " Correct any mismatch before replying."
                )
            if edit in incumbent:
                continue
            return dict(
                id=ident,
                labels=list(pair),
                severity=dict(strength),
                support=dict(support),
                edit=edit,
                variants=list(propose(incumbent, [edit])),
            )
    return None
