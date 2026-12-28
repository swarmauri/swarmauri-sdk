from swarmauri_core.guardrails.IGuardrailContext import IGuardrailContext
from swarmauri_core.guardrails.IGuardrailResult import IGuardrailResult
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails.GuardrailBase import GuardrailBase
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from pathlib import Path
from contextlib import closing
import sqlite3
from pydantic import Field, field_validator
from swarmauri_base.guardrails.enforcement import GuardrailDenied


@ComponentBase.register_type(GuardrailBase, "TokenBudgetPolicy")
class TokenBudgetPolicy(GuardrailBase):
    """Reserve up to three model calls per persistent ledger with
    framed input and output limits."""

    type: Literal["TokenBudgetPolicy"] = "TokenBudgetPolicy"
    ledger: Path = Field(frozen=True)

    @field_validator("ledger")
    @classmethod
    def absolute(cls, path):
        if str(path) == ":memory:":
            raise ValueError("Persistent path required")
        return path.resolve()

    @staticmethod
    def _budget(context):
        n = context.metadata.get("input_tokens")
        m = context.metadata.get("max_tokens")
        return (
            context.operation == "generate"
            and type(n) is int
            and type(m) is int
            and 1 <= n <= 600
            and 1 <= m <= 400
            and n + m <= 1000
        )

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        if not self._budget(context):
            return GuardrailResult(False, "Invalid framed token budget")
        try:
            self.ledger.stat()
        except FileNotFoundError:
            return GuardrailResult(True)
        except OSError:
            return GuardrailResult(False, "Unreadable ledger")
        try:
            with closing(
                sqlite3.connect(self.ledger.as_uri() + "?mode=ro", uri=True)
            ) as db:
                spent = db.execute(
                    "SELECT COUNT(*) FROM model_calls"
                ).fetchone()[0]
        except sqlite3.Error:
            return GuardrailResult(False, "Invalid ledger")
        return GuardrailResult(
            spent < 3, None if spent < 3 else "Session limit"
        )

    def claim(self, context: GuardrailContext) -> None:
        if not self._budget(context):
            raise GuardrailDenied(
                GuardrailResult(False, "Invalid framed token budget")
            )
        with closing(sqlite3.connect(self.ledger)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            db.execute(
                "CREATE TABLE IF NOT EXISTS model_calls ("
                "slot INTEGER PRIMARY KEY CHECK(slot BETWEEN 1 AND 3),"
                "inputs INTEGER, outputs INTEGER)"
            )
            spent = db.execute("SELECT COUNT(*) FROM model_calls").fetchone()[
                0
            ]
            if spent >= 3:
                raise GuardrailDenied(GuardrailResult(False, "Session limit"))
            db.execute(
                "INSERT INTO model_calls VALUES(?,?,?)",
                (
                    spent + 1,
                    context.metadata["input_tokens"],
                    context.metadata["max_tokens"],
                ),
            )
