"""Discover installed SDK variants by their declared resource group."""

from importlib.metadata import entry_points


def get_classes_from_module(module_name: str, *, missing_ok: bool = False):
    group = module_name.lower()
    if not group.endswith("s"):
        group += "s"
    entries = entry_points(group="swarmauri." + group)
    if not entries and not missing_ok:
        raise ModuleNotFoundError(
            f"Resource '{module_name}' is not registered."
        )
    return {entry.name: entry.load() for entry in entries}


def get_class_from_module(module_name: str, class_name: str):
    classes = get_classes_from_module(module_name)
    if class_name not in classes:
        raise AttributeError(class_name)
    return classes[class_name]
