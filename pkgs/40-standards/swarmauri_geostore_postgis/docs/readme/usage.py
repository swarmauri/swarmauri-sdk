from swarmauri_geostore_postgis import PostgisGeoStore


def create_store(connect):
    return PostgisGeoStore(connect=connect)
