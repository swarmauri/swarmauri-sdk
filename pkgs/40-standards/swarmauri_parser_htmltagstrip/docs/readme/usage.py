from swarmauri_parser_htmltagstrip import HTMLTagStripParser

parser = HTMLTagStripParser()
assert parser.parse("<b>Hello</b>")[0].content == "Hello"
