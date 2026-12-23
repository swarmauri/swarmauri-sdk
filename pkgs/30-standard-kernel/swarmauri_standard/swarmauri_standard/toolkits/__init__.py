from .._removed import removed

_REPLACEMENTS = {"AccessibilityToolkit": "swarmauri_toolkit_accessibility"}


def __getattr__(name: str):
    if name in _REPLACEMENTS:
        removed(f"{__name__}.{name}", _REPLACEMENTS[name])
    raise AttributeError(name)
