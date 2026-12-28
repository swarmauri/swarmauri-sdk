from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_georecords_default import GeoPoint, GeoRecord
from swarmauri_geostore_sqlite import SqliteGeoStore

with TemporaryDirectory() as root:
    path = Path(root) / "places.db"
    point = GeoPoint(0, 179)
    SqliteGeoStore(path=path).put(GeoRecord("port", point))
    print(SqliteGeoStore(path=path).nearest(point, 1)[0].record.id)
