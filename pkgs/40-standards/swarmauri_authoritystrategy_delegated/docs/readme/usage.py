from swarmauri_authoritystrategy_delegated import DelegatedAuthorityStrategy


async def issue(service, request, context):
    strategy = DelegatedAuthorityStrategy(
        delegations=service, recipient="reviewer"
    )
    return await strategy.credential(request, context, "reviewer")
