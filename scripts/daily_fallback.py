"""Mac backup for one evening issue. Never replay a backlog on login."""
from datetime import datetime, timedelta, timezone
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(os.environ.get("ECON_RADAR_ROOT", Path(__file__).resolve().parents[1]))
KST = timezone(timedelta(hours=9))


def due(now):
    local = now.astimezone(KST)
    if (local.hour, local.minute) < (21, 30):
        return None
    return local.date().isoformat()


def has_issue(repo, day):
    paths = [f"vault/{folder}/{day}.{ext}" for folder, ext in
             (("daily", "md"), ("push", "md"), ("email", "html"), ("html", "html"))]
    return bool(subprocess.check_output(
        ["git", "ls-tree", "--name-only", "origin/main", "--", *paths], cwd=repo))


# Retry only read-only fetches. Never repeat a push or a delivery request.
TRANSIENT = ("could not resolve host", "temporary failure in name resolution",
             "network is unreachable", "no route to host", "connection timed out",
             "operation timed out", "connection reset by peer")


def fetch_main(repo, env=None):
    for attempt in range(4):
        try:
            subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=repo,
                           check=True, stdin=subprocess.DEVNULL, timeout=60,
                           env=dict(os.environ if env is None else env, LC_ALL="C"),
                           stderr=subprocess.PIPE, text=True, errors="replace")
            return
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
            detail = exc.stderr or ""
            if isinstance(detail, bytes):
                detail = detail.decode(errors="replace")
            temporary = isinstance(exc, subprocess.TimeoutExpired) or any(
                message in detail.lower() for message in TRANSIENT)
            if not temporary or attempt == 3:
                print(datetime.now(KST), "git fetch 실패", detail.strip(), file=sys.stderr)
                raise
            print(datetime.now(KST), f"일시적 연결 오류. 30초 후 git fetch 재시도 {attempt+1}/3",
                  flush=True)
            time.sleep(30)


def main():
    day = due(datetime.now(KST))
    if not day:
        print("발행 시간 전입니다. 지난 호는 자동으로 보내지 않습니다.")
        return
    # Do not inherit CI credentials or its model selection.
    env = os.environ.copy()
    for key in ("OPENAI_API_KEY", "CODEX_API_KEY", "ANTHROPIC_API_KEY", "AI_MODEL"):
        env.pop(key, None)
    env["AI_PROVIDER"] = "codex"
    fetch_main(ROOT, env)
    if due(datetime.now(KST)) != day:
        return
    if has_issue(ROOT, day):
        print(day, "원격에 발행 파일이 있어 건너뜁니다.")
        return
    cache = Path.home() / "Library/Caches/econ-radar"
    cache.mkdir(parents=True, exist_ok=True)
    remote = subprocess.check_output(["git", "remote", "get-url", "origin"],
                                     text=True, cwd=ROOT).strip()
    with tempfile.TemporaryDirectory(prefix=day+"-", dir=cache) as folder:
        work = Path(folder)
        def run(*cmd):
            subprocess.run(cmd, cwd=work, check=True, env=env, stdin=subprocess.DEVNULL)
        run("git", "clone", "-q", "--single-branch", "--branch", "main", remote, ".")
        if has_issue(work, day):
            return
        run(sys.executable, "scripts/run_daily_pipeline.py", day, "--provider", "codex")
        run(sys.executable, "scripts/validate_daily_contract.py", day,
            "--provider", "codex", "--require-rendered")
        fetch_main(work, env)
        if has_issue(work, day) or due(datetime.now(KST)) != day:
            print(day, "다른 실행에서 발행했거나 날짜가 바뀌어 중단합니다.")
            return
        run(sys.executable, "scripts/manual_publish.py", "--dates", day,
            "--provider", "codex", "--skip-generate", "--worktree", str(work))


if __name__ == "__main__":
    main()
