import json

import pytest

import factcheck

ITEM = {"item": "stat.1", "claim": "rainfall", "source": "1", "pass": False, "note": "unconfirmed"}
KEY = "private-test-key"


@pytest.fixture
def setup(tmp_path, monkeypatch):
    folder = tmp_path / "issue"
    folder.mkdir()
    for name in ("en.json", "id.json", "calc.out.json"):
        (folder / name).write_text("{}")
    (folder / "calc.py").write_text('print("{}")')
    (tmp_path / "GEMINI.md").write_text("## id.json\nRequired Indonesian labels")
    evidence = tmp_path / "evidence.json"
    evidence.write_text(json.dumps({"sources": [{"status": 404, "text": ""}]}))
    monkeypatch.setattr(factcheck.time, "sleep", lambda seconds: None)
    return folder, evidence, tmp_path


def response(items, status=200, finish="STOP"):
    class Response:
        status_code = status

        def json(self):
            return {"candidates": [{"finishReason": finish, "content": {"parts": [{"text": json.dumps(items)}]}}]}
    return Response()


def test_one_structured_request_preserves_failed_claims(setup, monkeypatch):
    folder, evidence, root = setup
    calls = []

    def post(url, headers, json, timeout):
        assert KEY not in url and headers == {"x-goog-api-key": KEY}
        assert "tools" not in json and json["generationConfig"]["responseMimeType"] == "application/json"
        assert '"status": 404' in json["contents"][0]["parts"][0]["text"]
        calls.append(url)
        return response([ITEM])

    monkeypatch.setattr(factcheck.requests, "post", post)
    assert factcheck.factcheck(folder, KEY, "gemini-3.5-flash-lite", evidence, root) == [ITEM]
    assert json.loads((folder / "check.json").read_text()) == [ITEM]
    assert len(calls) == 1


@pytest.mark.parametrize("items", [[], {}, [dict(ITEM, **{"pass": "true"})], [dict(ITEM, claim=None)], [{}]])
def test_invalid_report_never_reuses_previous_approval(setup, monkeypatch, items):
    folder, evidence, root = setup
    (folder / "check.json").write_text(json.dumps([dict(ITEM, **{"pass": True})]))
    monkeypatch.setattr(factcheck.requests, "post", lambda *a, **kw: response(items))
    with pytest.raises(ValueError):
        factcheck.factcheck(folder, KEY, "gemini-3.5-flash-lite", evidence, root)
    assert not (folder / "check.json").exists()


def test_retries_service_error_but_rejects_truncated_report(setup, monkeypatch):
    folder, evidence, root = setup
    replies = iter([response(None, 503), response([ITEM], finish="MAX_TOKENS")])
    monkeypatch.setattr(factcheck.requests, "post", lambda *a, **kw: next(replies))
    with pytest.raises(ValueError, match="complete report"):
        factcheck.factcheck(folder, KEY, "gemini-3.5-flash-lite", evidence, root)
    assert not (folder / "check.json").exists()


def test_http_failure_does_not_print_the_api_key(setup, monkeypatch):
    folder, evidence, root = setup
    monkeypatch.setattr(factcheck.requests, "post", lambda *a, **kw: response(None, 403))
    with pytest.raises(RuntimeError) as error:
        factcheck.factcheck(folder, KEY, "gemini-3.5-flash-lite", evidence, root)
    assert "403" in str(error.value) and KEY not in str(error.value)


def test_fallback_provider_uses_bearer_json_mode_and_unwraps_items(setup, monkeypatch):
    folder, evidence, root = setup

    def post(url, headers, json, timeout):
        assert url == "https://api.example.com/v1/chat/completions"
        assert headers == {"Authorization": f"Bearer {KEY}"} and json["response_format"] == {"type": "json_object"}
        content = {"items": [ITEM]}
        return type("R", (), {"status_code": 200, "json": lambda self: {"choices": [
            {"finish_reason": "stop", "message": {"content": __import__("json").dumps(content)}}]}})()

    monkeypatch.setattr(factcheck.requests, "post", post)
    assert factcheck.factcheck(folder, KEY, "m", evidence, root, base_url="https://api.example.com/v1/") == [ITEM]
    with pytest.raises(ValueError, match="https"):
        factcheck.factcheck(folder, KEY, "m", evidence, root, base_url="http://api.example.com")


def test_survives_two_overloaded_replies_in_a_row(setup, monkeypatch):
    # Gemini 503s often come in pairs; a single retry left the repaired issue without check.json.
    folder, evidence, root = setup
    replies = iter([response(None, 503), response(None, 503), response([ITEM])])
    monkeypatch.setattr(factcheck.requests, "post", lambda *a, **kw: next(replies))
    assert factcheck.factcheck(folder, KEY, "gemini-3.5-flash-lite", evidence, root) == [ITEM]
    assert json.loads((folder / "check.json").read_text()) == [ITEM]


def test_gives_up_after_three_overloaded_replies(setup, monkeypatch):
    folder, evidence, root = setup
    calls = []

    def post(*a, **kw):
        calls.append(1)
        return response(None, 503)

    monkeypatch.setattr(factcheck.requests, "post", post)
    with pytest.raises(RuntimeError, match="503"):
        factcheck.factcheck(folder, KEY, "gemini-3.5-flash-lite", evidence, root)
    assert len(calls) == 3 and not (folder / "check.json").exists()


def test_retries_a_dropped_connection_without_printing_the_key(setup, monkeypatch):
    folder, evidence, root = setup
    replies = iter([factcheck.requests.ConnectionError(f"reset {KEY}"), response([ITEM])])

    def post(*a, **kw):
        reply = next(replies)
        if isinstance(reply, Exception):
            raise reply
        return reply

    monkeypatch.setattr(factcheck.requests, "post", post)
    assert factcheck.factcheck(folder, KEY, "gemini-3.5-flash-lite", evidence, root) == [ITEM]

    monkeypatch.setattr(factcheck.requests, "post", lambda *a, **kw: (_ for _ in ()).throw(
        factcheck.requests.Timeout(f"slow {KEY}")))
    with pytest.raises(RuntimeError) as error:
        factcheck.factcheck(folder, KEY, "gemini-3.5-flash-lite", evidence, root)
    assert "Timeout" in str(error.value) and KEY not in str(error.value)
