"""Run the delegated invocation example locally."""

import asyncio

from swarmauri_invocationrecords_default import (
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
from swarmauri_invoker_delegated import DelegatedInvoker


async def main():
    from pathlib import Path
    from tempfile import TemporaryDirectory

    from swarmauri_workflow_documentassistant import DocumentAssistantWorkflow
    from swarmauri_workflowfixtures_local import (
        ScriptedDocumentModel,
        ephemeral_tokens,
    )

    tokens, kid, issuer = await ephemeral_tokens()
    permission = Permission("documents:read", "document:123", "studio")
    with TemporaryDirectory() as directory:
        app = DocumentAssistantWorkflow.create(
            Path(directory),
            tokens=tokens,
            kid=kid,
            issuer=issuer,
            model_factory=ScriptedDocumentModel,
            authorize=lambda user, p: user == "editor" and p == permission,
            documents={"document:123": "Winter issue"},
            permission=permission,
        )
        run = app.start("editor")
        context = InvocationContext(
            "agent:assistant", run.task_id, run.state["grant_id"]
        )
        request = InvocationRequest(
            "call-1",
            "assistant-to-documents",
            run.task_id,
            "read",
            permission,
            {"resource": permission.target},
        )
        invoker = DelegatedInvoker(backend=app.runtime.invoker)
        result = await invoker.invoke(request, context)
        print(result.value)
        app.runtime.delegations.revoke(context.grant_id)
        try:
            await invoker.invoke(request, context)
        except PermissionError:
            print("revoked")


if __name__ == "__main__":
    asyncio.run(main())
