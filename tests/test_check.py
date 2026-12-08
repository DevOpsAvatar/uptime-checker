import json
from datetime import timedelta

import check


class FakeResponse:
    def __init__(self, status_code):
        self.status_code = status_code
        self.elapsed = timedelta(milliseconds=120)


def test_invalid_url_is_down():
    result = check.check_site("https://this-site-does-not-exist.invalid")
    assert result["state"] == "DOWN"
    assert result["code"] == "-"


def test_status_200_is_up(monkeypatch):
    monkeypatch.setattr(check.requests, "get", lambda *a, **k: FakeResponse(200))
    result = check.check_site("https://example.com")
    assert result["state"] == "UP"
    assert result["time_ms"] == 120


def test_status_404_is_down(monkeypatch):
    monkeypatch.setattr(check.requests, "get", lambda *a, **k: FakeResponse(404))
    assert check.check_site("https://example.com")["state"] == "DOWN"


def test_load_sites_skips_blank_lines(tmp_path):
    sites = tmp_path / "sites.txt"
    sites.write_text("https://a.com\n\n   \nhttps://b.com\n")
    assert check.load_sites(str(sites)) == ["https://a.com", "https://b.com"]


def test_save_results_appends(tmp_path):
    path = tmp_path / "results" / "history.json"
    check.save_results(str(path), [{"site": "a"}])
    check.save_results(str(path), [{"site": "b"}])
    assert len(json.loads(path.read_text())) == 2


def test_corrupted_history_does_not_crash(tmp_path):
    path = tmp_path / "history.json"
    path.write_text("garbage")
    check.save_results(str(path), [{"site": "a"}])
    assert len(json.loads(path.read_text())) == 1
