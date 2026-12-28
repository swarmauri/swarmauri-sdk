import asyncio
from swarmauri_workflowfixtures_local import ephemeral_tokens

service, kid, issuer = asyncio.run(ephemeral_tokens())
print(issuer)
