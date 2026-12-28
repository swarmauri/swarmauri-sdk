"""Legacy catch point for conversation indexing failures."""


class IndexErrorWithContext(IndexError):
    """Preserve the original failure without inspecting or printing frames."""

    def __init__(self, original_exception):
        super().__init__(original_exception)
        self.original_exception = original_exception
