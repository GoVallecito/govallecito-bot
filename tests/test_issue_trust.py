"""Issues opened by outsiders must never count as our own notifications."""
import io
import json

import pytest

from wx import notify as N

TITLE = "[review] school_call draft for 2026-12-22"


def _serve(monkeypatch, items):
    monkeypatch.setattr(N.urllib.request, "urlopen",
                        lambda *a, **k: io.BytesIO(json.dumps(items).encode()))


def _issue(login, assoc):
    return {"number": 1, "title": TITLE, "user": {"login": login}, "author_association": assoc}


@pytest.mark.parametrize("login,assoc", [
    ("stranger", "NONE"), ("stranger", "CONTRIBUTOR"), ("github-actions", "NONE")])
def test_an_outsiders_issue_does_not_suppress_the_notification(monkeypatch, login, assoc):
    _serve(monkeypatch, [_issue(login, assoc)])
    assert N._open_issue_titled("o/r", "t", TITLE) is None


@pytest.mark.parametrize("login,assoc", [
    ("github-actions[bot]", "NONE"), ("owner", "OWNER"), ("helper", "COLLABORATOR")])
def test_our_own_issue_still_dedupes(monkeypatch, login, assoc):
    _serve(monkeypatch, [_issue("stranger", "NONE"), _issue(login, assoc)])
    assert N._open_issue_titled("o/r", "t", TITLE)["user"]["login"] == login


def test_an_issue_with_no_author_is_not_trusted(monkeypatch):
    _serve(monkeypatch, [{"number": 1, "title": TITLE}])
    assert N._open_issue_titled("o/r", "t", TITLE) is None
