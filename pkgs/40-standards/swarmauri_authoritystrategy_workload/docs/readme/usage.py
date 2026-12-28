from swarmauri_authoritystrategy_workload import WorkloadAuthorityStrategy


def configure(tokens, policy, permission):
    return WorkloadAuthorityStrategy(
        tokens=tokens,
        policy=policy,
        permissions={"reader": (permission,)},
        issuer="https://issuer.example",
        kid="reader-key",
    )
