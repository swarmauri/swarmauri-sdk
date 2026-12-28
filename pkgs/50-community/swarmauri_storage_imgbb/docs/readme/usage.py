from swarmauri_storage_imgbb import ImgBBStorage


def upload(path, api_key, client):
    storage = ImgBBStorage(api_key=api_key, client=client)
    return storage.upload_file(path, expiration=600).url
