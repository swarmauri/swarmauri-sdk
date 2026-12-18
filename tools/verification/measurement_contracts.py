"""Inventory standalone SDK measurements without importing optional dependencies."""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def inventory():
    for member in sorted((ROOT / "pkgs").glob("*/swarmauri_measurement_*")):
        for path in sorted((member / member.name).glob("*.py")):
            for cls in ast.parse(path.read_text(encoding="utf-8-sig")).body:
                if not isinstance(cls, ast.ClassDef) or not cls.name.endswith("Measurement"):
                    continue
                parents = [ast.unparse(b) for b in cls.bases]
                method = next((m for m in cls.body if getattr(m, "name", "") == "evaluate"), None)
                yield member, cls.name, parents, method


if __name__ == "__main__":
    for member, name, parents, method in inventory():
        signature = ast.unparse(method.args) if method else "inherited"
        result = ast.unparse(method.returns) if method and method.returns else "-"
        print(member.name, name, ",".join(parents), signature, result, sep="	")
