def prune_rules(policy, score, *, exposed=None):
    """Drop one instruction at a time only on Pareto non-regression."""
    if isinstance(policy, str):
        raise ValueError("Expected a rule sequence")
    current = tuple(policy)

    def checked(ids):
        from math import isfinite

        vector = tuple(score(ids))
        if not vector or any(
            type(v) not in (float, int) or not isfinite(v) for v in vector
        ):
            raise ValueError("Invalid objective vector")
        return vector

    baseline = checked(current)
    while current:
        for i in range(len(current)):
            candidate = current[:i] + current[i + 1 :]
            if exposed is not None and not exposed(current, candidate):
                continue
            vector = checked(candidate)
            if len(vector) != len(baseline):
                raise ValueError("Changed objectives")
            if all(a >= b for a, b in zip(vector, baseline)):
                current, baseline = candidate, vector
                break
        else:
            break
    return current
