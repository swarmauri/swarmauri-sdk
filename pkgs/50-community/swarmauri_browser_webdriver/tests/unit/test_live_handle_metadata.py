"""Check family registration and keep live handles out of metadata."""

import pytest
from swarmauri_base.browsers import BrowserContextBase, BrowserPageBase
from swarmauri_browser_webdriver.WebDriverBrowser import (
    WebDriverPage,
    WebDriverContext,
)


@pytest.mark.unit
def test_live_handle_metadata():
    obj = WebDriverPage("private-handle", "private-handle")
    assert isinstance(obj, BrowserPageBase)
    family = BrowserPageBase._registry["BrowserPageBase"]
    assert family["subtypes"][obj.type] is type(obj)
    assert "private-handle" not in obj.model_dump_json()
    assert "private-handle" not in repr(obj)
    obj = WebDriverContext("private-handle", "private-handle")
    assert isinstance(obj, BrowserContextBase)
    family = BrowserContextBase._registry["BrowserContextBase"]
    assert family["subtypes"][obj.type] is type(obj)
    assert "private-handle" not in obj.model_dump_json()
    assert "private-handle" not in repr(obj)
