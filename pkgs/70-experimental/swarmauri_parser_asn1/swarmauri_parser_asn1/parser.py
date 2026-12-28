from __future__ import annotations
from importlib import resources
from pathlib import Path
from typing import Literal
import json
from lark import Lark
from .transformer import Asn1ToIR
from .der_codec import decode_value
from .ir import Schema

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.parsers.ParserBase import ParserBase
from swarmauri_document_default import Document


GRAMMAR_PACKAGE = "swarmauri_parser_asn1.grammar"
GRAMMAR_FILE = "asn1.lark"


def _load_grammar_text() -> str:
    return (
        resources.files(GRAMMAR_PACKAGE)
        .joinpath(GRAMMAR_FILE)
        .read_text(encoding="utf-8")
    )


@ComponentBase.register_type(ParserBase, "ASN1Parser")
class ASN1Parser(ParserBase):
    """
    Grammar-driven ASN.1 parser using Lark Earley (MIT-only path).
    - Parses .asn modules into an IR
    - Decodes DER bytes into a JSON content Document
    """

    type: Literal["ASN1Parser"] = "ASN1Parser"

    def __init__(self, asn1_files: list[str]):
        super().__init__()
        grammar = _load_grammar_text()
        self._lark = Lark(
            grammar,
            parser="earley",
            lexer="dynamic",
            ambiguity="resolve",
            maybe_placeholders=True,
            cache=False,
        )
        self._schema = self._compile_modules(asn1_files)

    def _compile_modules(self, files) -> Schema:
        text = "\n".join(Path(p).read_text(encoding="utf-8") for p in files)
        tree = self._lark.parse(text)
        return Asn1ToIR().transform(tree)

    def parse(self, data: bytes | str | Path, type_name: str, **_):
        if isinstance(data, (str, Path)) and Path(data).exists():
            raw = Path(data).read_bytes()
        elif isinstance(data, str):
            s = data.strip().replace(" ", "")
            try:
                raw = bytes.fromhex(s)
            except Exception:
                import base64

                raw = base64.b64decode(data)
        elif isinstance(data, (bytes, bytearray)):
            raw = bytes(data)
        else:
            raise ValueError("Unsupported input type for `data`.")

        value, _end = decode_value(
            self._schema, self._schema.resolve(type_name), raw, 0
        )
        doc = Document(
            content=json.dumps(
                value, ensure_ascii=False, separators=(",", ":")
            ),
            metadata={
                "format": "asn.1",
                "codec": "der",
                "root_type": type_name,
            },
        )
        return [doc]
