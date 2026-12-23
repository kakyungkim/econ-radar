from datetime import datetime
from pathlib import Path
import subprocess
from unittest.mock import Mock
import pytest

from scripts import daily_fallback as backup
from scripts import manual_publish as publisher


def test_only_current_evening():
    for t in ("00:01", "09:00", "21:29"):
        assert backup.due(datetime.fromisoformat(f"2026-12-20T{t}+09:00")) is None
    for t in ("21:30", "22:30", "23:59"):
        assert backup.due(datetime.fromisoformat(f"2026-12-20T{t}+09:00")) == "2026-12-20"


@pytest.mark.parametrize("states, publishes", [
    ([True], 0), ([False, True], 0), ([False, False, True], 0),
    ([False, False, False], 1)])
def test_publish_once_only_if_still_missing(monkeypatch, tmp_path, states, publishes):
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.setenv("CODEX_API_KEY", "test")
    monkeypatch.setenv("OPENAI_API_KEY", "test")
    monkeypatch.setattr(backup, "due", lambda now: "2026-12-20")
    monkeypatch.setattr(backup, "has_issue", Mock(side_effect=states))
    monkeypatch.setattr(subprocess, "check_output", Mock(return_value="origin"))
    runner = Mock()
    monkeypatch.setattr(subprocess, "run", runner)
    backup.main()
    calls = [c.args[0] for c in runner.call_args_list]
    sent = [cmd for cmd in calls if "scripts/manual_publish.py" in cmd]
    assert len(sent) == publishes
    if sent:
        assert "--skip-generate" in sent[0] and "--weekly" not in sent[0]
        assert sent[0][sent[0].index("--dates")+1] == "2026-12-20"
        assert any("scripts/validate_daily_contract.py" in cmd for cmd in calls)
    for call in runner.call_args_list:
        assert not {"CODEX_API_KEY", "OPENAI_API_KEY"} & call.kwargs.get("env", {}).keys()


def test_real_git_feed_update_and_same_day_race(tmp_path):
    def git(folder, *args):
        return subprocess.check_output(["git", *args], cwd=folder, text=True).strip()
    origin = tmp_path / "origin"
    origin.mkdir()
    git(origin, "init")
    git(origin, "symbolic-ref", "HEAD", "refs/heads/main")
    git(origin, "config", "user.name", "test")
    git(origin, "config", "user.email", "test@example.org")
    (origin / "TODO.md").write_text("base")
    git(origin, "add", "TODO.md")
    git(origin, "commit", "-m", "base")
    remote = tmp_path / "remote.git"
    git(tmp_path, "clone", "--bare", str(origin), str(remote))
    git(origin, "remote", "add", "origin", str(remote))
    path = "vault/daily/2026-12-20.md"
    for name in ("first", "second"):
        git(tmp_path, "clone", str(remote), name)
        repo = tmp_path / name
        git(repo, "config", "user.name", "test")
        git(repo, "config", "user.email", "test@example.org")
        (repo / "TODO.md").write_text("local")
        (repo / path).parent.mkdir(parents=True)
        (repo / path).write_text(name)
    (origin / "feed").write_text("new")
    git(origin, "add", "feed")
    git(origin, "commit", "-m", "feed")
    git(origin, "push", "origin", "main")
    assert publisher.commit_and_push(tmp_path/"first", [path], "daily", False)
    assert not publisher.commit_and_push(tmp_path/"second", [path], "daily", False)
    assert git(remote, "show", "main:"+path) == "first"
    assert git(remote, "show", "main:TODO.md") == "base"
    assert (tmp_path/"first/TODO.md").read_text() == "local"


def fetch_failure(message="Could not resolve host: github.com"):
    return subprocess.CalledProcessError(128, ["git", "fetch"], stderr=message)


@pytest.mark.parametrize("reason", ["Could not resolve host: github.com",
                                    "Network is unreachable", "Connection timed out"])
def test_wake_retry(monkeypatch, reason):
    sleep = Mock()
    monkeypatch.setattr(backup.time, "sleep", sleep)
    runner = Mock(side_effect=[fetch_failure(reason), None])
    monkeypatch.setattr(subprocess, "run", runner)
    backup.fetch_main(Path.cwd())
    sleep.assert_called_once_with(30)
    assert runner.call_count == 2


@pytest.mark.parametrize("reason, attempts", [
    ("Authentication failed", 1), ("SSL certificate problem", 1),
    ("Could not resolve host: github.com", 4)])
def test_fetch_failure_limit(monkeypatch, reason, attempts):
    sleep = Mock()
    monkeypatch.setattr(backup.time, "sleep", sleep)
    runner = Mock(side_effect=fetch_failure(reason))
    monkeypatch.setattr(subprocess, "run", runner)
    with pytest.raises(subprocess.CalledProcessError):
        backup.fetch_main(Path.cwd())
    assert runner.call_count == attempts
    assert sleep.call_count == attempts - 1


def test_retry_after_render_never_regenerates_or_resends(monkeypatch, tmp_path):
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.setattr(backup, "due", lambda now: "2026-12-23")
    monkeypatch.setattr(backup, "has_issue", Mock(side_effect=[False, False, True]))
    monkeypatch.setattr(subprocess, "check_output", Mock(return_value="origin"))
    monkeypatch.setattr(backup.time, "sleep", Mock())
    runner = Mock(side_effect=[None, None, None, None, fetch_failure(), None])
    monkeypatch.setattr(subprocess, "run", runner)
    backup.main()
    calls = [c.args[0] for c in runner.call_args_list]
    assert sum("scripts/run_daily_pipeline.py" in cmd for cmd in calls) == 1
    assert not any("scripts/manual_publish.py" in cmd for cmd in calls)
