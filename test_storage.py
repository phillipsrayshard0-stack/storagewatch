import pytest

import storage

@pytest.fixture(autouse=True)
def stored_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "hello.txt").write_text("my first stored file")
    storage.put("hello.txt")
    

def test_unchanged_file_is_ok(capsys):
    storage.check()
    assert "OK hello.txt" in capsys.readouterr().out
    
def test_changed_file_is_damaged(capsys):
    (storage.DATA / "hello.txt").write_text("oops")
    storage.check()
    assert "DAMAGED hello.txt" in capsys.readouterr().out
    
def test_deleted_file_is_missing(capsys):
    (storage.DATA / "hello.txt").unlink()
    storage.check()
    assert "MISSING hello.txt" in capsys.readouterr().out 