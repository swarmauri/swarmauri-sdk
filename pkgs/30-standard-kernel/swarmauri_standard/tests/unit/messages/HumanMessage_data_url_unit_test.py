"""Verify that HumanMessage preserves already encoded image data URLs."""

from swarmauri_standard.messages.HumanMessage import HumanMessage


def test_image_data_url_is_preserved_without_filesystem_encoding():
    """Keep base64 image inputs intact for multimodal providers."""
    url = "data:image/png;base64,AA=="
    message = HumanMessage(
        content=[{"type": "image_url", "image_url": {"url": url}}]
    )
    assert message.content[0]["image_url"]["url"] == url


def test_file_access_is_explicit(tmp_path):
    from swarmauri_standard.messages.HumanMessage import HumanMessage

    path = tmp_path / "local.png"
    message = HumanMessage(
        content=[{"type": "image_url", "image_url": {"url": str(path)}}]
    )
    assert message.content[0]["image_url"]["url"] == str(path)
    path.write_bytes(b"abc")
    assert (
        HumanMessage.from_image_file(path).content[0]["image_url"]["url"]
        == "data:image/png;base64,YWJj"
    )
