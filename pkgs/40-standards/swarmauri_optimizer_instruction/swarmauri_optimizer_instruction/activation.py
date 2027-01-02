def activate_rules(policy, *, signals, rules, limit=None):
    """Keep the latest variant per applicable rule family."""
    if isinstance(policy, str) or isinstance(signals, str):
        raise ValueError("Expected collections of rule IDs")
    if limit is not None and (type(limit) is not int or limit < 1):
        raise ValueError("Invalid rule budget")
    signals = set(signals)
    chosen = {}
    for key in policy:
        if key not in rules:
            raise ValueError("Unknown rule")
        family, text = rules[key]
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Expected nonempty rule")
        if family in signals:
            chosen.pop(family, None)
            chosen[family] = key
    ids = list(chosen.values())
    if limit:
        ids = ids[-limit:]
    return tuple(dict.fromkeys(rules[k][1].strip() for k in ids))
