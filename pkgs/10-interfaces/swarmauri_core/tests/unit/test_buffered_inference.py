from swarmauri_core.inference import IBufferedInference


def test_buffered_client_requires_both_methods():
    class SyncOnly:
        def complete(self, payload, *, headers=None):
            return {"content": "ok"}

    class Client(SyncOnly):
        async def acomplete(self, payload, *, headers=None):
            return self.complete(payload, headers=headers)

    assert not isinstance(SyncOnly(), IBufferedInference)
    assert isinstance(Client(), IBufferedInference)
