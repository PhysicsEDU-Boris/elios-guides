import json

import unpublish


def test_unpublish_removes_entries_and_folders(tmp_path):
    site = tmp_path / "site"
    for date in ("2026-11-16", "2026-11-24"):
        (site / "issues" / date).mkdir(parents=True)
        (site / "issues" / date / "en.json").write_text("{}")
    guides = [{"date": "2026-11-24", "slug": "b"}, {"date": "2026-11-16", "slug": "a"}]
    (site / "manifest.json").write_text(json.dumps({"guides": guides, "updated": "old"}))

    assert unpublish.unpublish(site, ["2026-11-24", "2026-12-31"]) == ["2026-11-24"]

    manifest = json.loads((site / "manifest.json").read_text())
    assert [g["date"] for g in manifest["guides"]] == ["2026-11-16"]
    assert manifest["updated"] != "old"
    assert not (site / "issues" / "2026-11-24").exists()
    assert (site / "issues" / "2026-11-16" / "en.json").exists()


def test_unpublish_refuses_a_bad_date(tmp_path):
    import pytest
    (tmp_path / "manifest.json").write_text('{"guides": []}')
    with pytest.raises(SystemExit):
        unpublish.unpublish(tmp_path, ["../etc"])
