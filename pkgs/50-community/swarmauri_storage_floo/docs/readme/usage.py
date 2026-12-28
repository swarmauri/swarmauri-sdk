from io import BytesIO

from swarmauri_storage_floo import FlooStorageAdapter

adapter = FlooStorageAdapter.from_env("files", prefix="runs")
key = "latest/result.json"
uri = adapter.upload(key, BytesIO(b'{"status":"ok"}'))
print(uri)
print(adapter.download(key).read().decode("utf-8"))
