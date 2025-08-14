import pytest
from selene import browser


@pytest.fixture()
def size_browser():
    var = browser.config.window_height = 1080
    var = browser.config.window_width = 1980

