"""Demonstrate attenuation with a local JWT issuer and temporary stores."""

import asyncio
import time
from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_permission_default import Permission
from swarmauri_taskrecord_default import TaskRecord
from swarmauri_taskstore_sqlite import SqliteTaskStore
from swarmauri_grantstore_sqlite import SqliteGrantStore
from swarmauri_permission_explicit import ExplicitPermissionPolicy
from swarmauri_delegation_attenuating import AttenuatingDelegationService
from swarmauri_keyprovider_local import LocalKeyProvider
from swarmauri_keyspec_default import KeySpec
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
from swarmauri_base.crypto.enums import KeyUse, ExportPolicy
from swarmauri_tokens_jwt import JWTTokenService


async def run(path):
    keys = LocalKeyProvider()
    ref = await keys.create_key(
        KeySpec(
            klass=KeyClass.asymmetric,
            alg=KeyAlg.RSA_PSS_SHA256,
            uses=(KeyUse.SIGN, KeyUse.VERIFY),
            export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            size_bits=2048,
        )
    )
    issuer = "https://reference.local"
    tokens = JWTTokenService(keys, default_issuer=issuer)
    kid = ref.kid
    tasks = SqliteTaskStore(path=path / "tasks.db")
    read = Permission("read", "doc:123", "acme")
    write = Permission("write", "doc:123", "acme")
    tasks.create(
        TaskRecord(
            "review", "alice", "acme", (read, write), int(time.time()) + 300
        )
    )
    service = AttenuatingDelegationService(
        tasks=tasks,
        grants=SqliteGrantStore(path=path / "grants.db"),
        policy=ExplicitPermissionPolicy(),
        tokens=tokens,
        kid=kid,
        issuer=issuer,
        edges=frozenset({("editor", "reviewer"), ("reviewer", "helper")}),
    )
    root = service.root("review", "editor", (read, write), remaining_depth=1)
    service.validate(root.grant_id, "editor", write)
    print("ALLOW editor write doc:123")
    child = service.delegate(root.grant_id, "editor", "reviewer", (read,))
    cred = await service.credential(child.grant_id, "editor", "docs", read)

    async def check(label, permission, expected):
        try:
            result = await service.verify(cred.token, "docs", permission)
        except PermissionError as exc:
            if expected:
                raise
            print("DENY ", label, "-", exc)
        else:
            if not expected or result != child:
                raise AssertionError(label)
            print("ALLOW", label)

    await check("reviewer read doc:123", read, True)
    await check("reviewer write doc:123", write, False)
    await check(
        "reviewer read doc:456", Permission("read", "doc:456", "acme"), False
    )
    await check(
        "reviewer read in another tenant",
        Permission("read", "doc:123", "other"),
        False,
    )
    try:
        service.delegate(child.grant_id, "reviewer", "helper", (read,))
    except PermissionError as exc:
        print("DENY  reviewer delegate to helper -", exc)
    else:
        raise AssertionError("Depth limit failed")
    service.revoke(root.grant_id)
    await check("reviewer read doc:123 after root revocation", read, False)


def main():
    with TemporaryDirectory() as folder:
        asyncio.run(run(Path(folder)))
