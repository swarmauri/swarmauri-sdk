from dataclasses import dataclass


@dataclass(frozen=True)
class ConfusionMatrix:
    true_positive: int
    false_positive: int
    false_negative: int
    true_negative: int | None = None

    def __post_init__(self):
        counts = (self.true_positive, self.false_positive, self.false_negative)
        if self.true_negative is not None:
            counts += (self.true_negative,)
        if any(type(n) is not int or n < 0 for n in counts):
            raise ValueError("Expected nonnegative integer counts")
