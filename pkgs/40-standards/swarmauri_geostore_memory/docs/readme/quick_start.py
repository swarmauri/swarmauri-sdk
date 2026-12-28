from swarmauri_georecords_default import GeoPoint, GeoRecord
from swarmauri_geostore_memory import MemoryGeoStore

store = MemoryGeoStore()
store.put(GeoRecord("harbor", GeoPoint(51.5, -0.1)))
print(store.nearest(GeoPoint(51.5, -0.1), 1)[0].record.id)
