"""SDK-specific package eligibility. The runner owns resource checks."""

import sys


def eligible(member):
    family = member.split("/")[-1].split("_")
    if len(family) < 3 or family[1] not in {
        "measurement",
        "metric",
        "similarity",
        "norm",
        "middleware",
    }:
        return False
    return "mutualinformation" not in member


if __name__ == "__main__":
    sys.exit(0 if eligible(sys.argv[1]) else 1)
