from importlib.metadata import version

import mto

assert mto.__version__ == version("mto")
assert mto.PLANNING_STAGE is True
