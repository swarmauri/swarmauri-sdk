from swarmauri_storage_floo import FlooStorageAdapter

adapter = FlooStorageAdapter.from_env("files")
print(adapter.root_uri)
