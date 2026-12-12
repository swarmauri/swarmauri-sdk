from swarmauri_document_default import Document

doc = Document(content="Welcome")
assert Document.model_validate_json(doc.model_dump_json()).content == "Welcome"
