import importlib

package = importlib.import_module("jumbl")
assert package.__name__ == "jumbl"
