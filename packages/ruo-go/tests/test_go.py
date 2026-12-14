"""Tests for the Ruo Go client contract."""

from __future__ import annotations

import pytest
from ruo_go import MobileHost, RuoGoApp, parseRuoUrl


class FakeHost(MobileHost):
    def __init__(self) -> None:
        self.urls: list[str] = []
        self.closed = False

    def openUrl(self, url: str) -> None:
        self.urls.append(url)

    def close(self) -> None:
        self.closed = True


def test_connect_opens_the_dev_server() -> None:
    host = FakeHost()
    app = RuoGoApp.fromAddress("ruo://192.168.1.72:43537", host)

    url = app.connect()

    assert url == "http://192.168.1.72:43537/"
    assert host.urls == [url]
    assert app.session.eventsUrl == "http://192.168.1.72:43537/events"

    app.quit()
    assert host.closed


def test_invalid_address_is_rejected() -> None:
    with pytest.raises(ValueError):
        parseRuoUrl("ftp://example.com")


def test_ruo_url_becomes_the_web_address() -> None:
    from ruo_go import RuoGoSession, parseRuoUrl

    assert parseRuoUrl("ruo://192.168.1.72:43537") == "http://192.168.1.72:43537/"
    assert parseRuoUrl("http://127.0.0.1:8000/") == "http://127.0.0.1:8000/"
    session = RuoGoSession("ruo://192.168.1.72:43537")
    assert session.webUrl == "http://192.168.1.72:43537/"
    assert session.eventsUrl == "http://192.168.1.72:43537/events"
    with pytest.raises(ValueError):
        parseRuoUrl("ftp://example.com")
