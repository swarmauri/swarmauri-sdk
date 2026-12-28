from math import atan, atan2, cos, hypot, pi, radians, sin, sqrt, tan
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.metrics.MetricChecksMixin import MetricChecksMixin
from swarmauri_core.geo_stores import IGeoPoint

# WGS84 ellipsoid constants.
_A = 6_378_137.0
_F = 1 / 298.257223563
_B = _A * (1 - _F)
_E2 = _F * (2 - _F)
_EP2 = _E2 / (1 - _E2)

# Positive abscissae and their weights for 16-point Gauss–Legendre integration.
_QUADRATURE = (
    (0.09501250983763744, 0.1894506104550685),
    (0.2816035507792589, 0.1826034150449236),
    (0.4580167776572274, 0.16915651939500254),
    (0.6178762444026438, 0.14959598881657673),
    (0.755404408355003, 0.12462897125553388),
    (0.8656312023878318, 0.09515851168249279),
    (0.9445750230732326, 0.062253523938647894),
    (0.9894009349916499, 0.027152459411754096),
)


def _integral(start, stop, integrand):
    half = (stop - start) / 2
    center = start + half
    return half * sum(
        weight
        * (integrand(center - node * half) + integrand(center + node * half))
        for node, weight in _QUADRATURE
    )


def _meridian(start, stop):
    return abs(
        _integral(
            start,
            stop,
            lambda phi: _A * (1 - _E2) / (1 - _E2 * sin(phi) ** 2) ** 1.5,
        )
    )


def _auxiliary_arc(beta1, beta2, azimuth):
    """Return the longitude difference and auxiliary-sphere arc."""
    sin_azimuth = sin(azimuth)
    cos_azimuth = cos(azimuth)
    sin_beta1, cos_beta1 = sin(beta1), cos(beta1)
    sin_beta2 = sin(beta2)
    # Avoid subtracting nearly equal squared cosines.
    difference = sin(beta1 + beta2) * sin(beta1 - beta2)
    start_cos = cos_azimuth * cos_beta1
    stop_cos = sqrt(max(0, start_cos**2 + difference))
    sin_alpha0 = sin_azimuth * cos_beta1
    cos_alpha0 = hypot(cos_azimuth, sin_azimuth * sin_beta1)
    sigma1 = atan2(sin_beta1, start_cos)
    cross = start_cos * sin_beta2 - sin_beta1 * stop_cos
    sigma12 = atan2(
        max(0, cross), start_cos * stop_cos + sin_beta1 * sin_beta2
    )
    omega12 = atan2(
        sin_alpha0 * max(0, cross),
        start_cos * stop_cos + sin_alpha0**2 * sin_beta1 * sin_beta2,
    )

    # Rationalizing d(lambda - omega)/d(sigma) removes the pole singularity.
    def correction(sigma):
        return (
            -_E2
            * sin_alpha0
            / (1 + sqrt(1 - _E2 * (1 - (cos_alpha0 * sin(sigma)) ** 2)))
        )

    longitude = omega12 + _integral(sigma1, sigma1 + sigma12, correction)
    return longitude, sigma1, sigma12, cos_alpha0


@ComponentBase.register_type(MetricBase, "WGS84GeodesicMetric")
class WGS84GeodesicMetric(MetricChecksMixin, MetricBase):
    """Inverse surface geodesic using Karney's auxiliary-sphere equations."""

    type: Literal["WGS84GeodesicMetric"] = "WGS84GeodesicMetric"

    def distance(self, x: IGeoPoint, y: IGeoPoint) -> float:
        if x == y:
            return 0.0
        # Stable ordering fixes the symmetry of floating-point evaluation.
        first, second = sorted(
            (x, y), key=lambda p: (-abs(p.latitude), p.latitude, p.longitude)
        )
        delta = abs(first.longitude - second.longitude)
        if delta > 180:
            delta = 360 - delta
        longitude = radians(delta)
        phi1, phi2 = radians(first.latitude), radians(second.latitude)
        if abs(first.latitude) == 90 or not delta:
            return _meridian(phi1, phi2)
        if delta == 180:
            return min(
                _meridian(phi1, pole) + _meridian(phi2, pole)
                for pole in (-pi / 2, pi / 2)
            )
        if phi1 > 0:
            phi1, phi2 = -phi1, -phi2
        if not phi1 and not phi2 and longitude <= (1 - _F) * pi:
            return _A * longitude
        beta1, beta2 = (atan((1 - _F) * tan(phi)) for phi in (phi1, phi2))
        lower = pi / 2 if not phi1 and not phi2 else 0.0
        upper = pi
        # The canonical branch is monotone in the initial azimuth.
        for _ in range(64):
            azimuth = (lower + upper) / 2
            if azimuth == lower or azimuth == upper:
                break
            reached, _, _, _ = _auxiliary_arc(beta1, beta2, azimuth)
            if reached < longitude:
                lower = azimuth
            else:
                upper = azimuth
        _, start, arc, cos_alpha0 = _auxiliary_arc(
            beta1, beta2, (lower + upper) / 2
        )
        k2 = _EP2 * cos_alpha0**2
        return _B * _integral(
            start, start + arc, lambda sigma: sqrt(1 + k2 * sin(sigma) ** 2)
        )
