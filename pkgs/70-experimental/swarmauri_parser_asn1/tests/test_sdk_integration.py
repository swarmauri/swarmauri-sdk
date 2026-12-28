"""Exercise both installed entry points with the real SDK bases."""

import subprocess
import sys


def test_clean_sdk_imports_and_decoding():
    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """
from swarmauri_base.parsers.ParserBase import ParserBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_document_default import Document
from swarmauri_parser_asn1.parser import ASN1Parser
from swarmauri_parser_asn1.tool import ASN1EncodeTool
parser = ASN1Parser(["specs/Example.asn"])
tool = ASN1EncodeTool(["specs/Example.asn"])
assert isinstance(parser, ParserBase)
assert isinstance(tool, ToolBase)
doc, = parser.parse("300A02012A160548656C6C6F", "Question")
assert isinstance(doc, Document)
assert doc.content == '{"id":42,"question":"Hello"}'
""",
        ],
        check=True,
    )
