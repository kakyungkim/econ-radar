import os
from pathlib import Path
from scripts.run_daily_pipeline import provider_env


def test_key_scope(monkeypatch):
    for provider, key in [('codex','CODEX_API_KEY'), ('claude','ANTHROPIC_API_KEY')]:
        monkeypatch.setenv('CODEX_API_KEY','codex')
        monkeypatch.setenv('ANTHROPIC_API_KEY','claude')
        env = provider_env(provider)
        assert env[key] == provider
        for name in ('CODEX_API_KEY','ANTHROPIC_API_KEY'):
            assert name not in os.environ
            assert (name in env) == (name == key)


def test_publish_after_push_only():
    workflow = (Path(__file__).resolve().parents[1]/'.github/workflows/ai-daily.yml').read_text()
    before, generate = workflow.split('- name: Generate and validate')
    assert 'secrets.OPENAI_API_KEY' not in before
    assert 'CODEX_API_KEY:' in generate and 'secrets.OPENAI_API_KEY' in generate
    assert generate.index('git push') < generate.index('echo "pushed=true"')
    publish = generate.split("steps.publish.outputs.pushed == 'true' && inputs.force != true")[1]
    for channel in ('daily-blog-publish', 'telegram-push', 'email-push'):
        assert f'gh workflow run {channel}.yml --ref main -f date="$DATE"' in publish


def test_layout_checks_renderer_output():
    from scripts.check_daily_layout import check_layout
    text = "**At a Glance**\n요약\n\n## Today's Top 5\n" + "".join(
        f"### {i}. 제목\n기사 본문\n출처: [기관](https://example.org/{i})\n" for i in range(1, 6))
    assert not check_layout(text)
    assert check_layout(text.replace('**At a Glance**', '## 요약'))
    assert check_layout(text.replace('### 5.', '5.'))
    assert check_layout(text.replace('출처:', '참고'))


def test_repair_once_and_revalidate(monkeypatch, tmp_path):
    from scripts import run_daily_pipeline as pipeline
    from unittest.mock import Mock
    from types import SimpleNamespace
    for codes, expected, attempts in [([0, 0], True, 0), ([1, 0, 0, 0], True, 1),
                                      ([0, 1, 0, 0, 1], False, 1), ([1, 0, 1], False, 1)]:
        runner = Mock(side_effect=[SimpleNamespace(returncode=c) for c in codes])
        monkeypatch.setattr(pipeline, 'run', runner)
        assert pipeline.validate_draft(tmp_path/'draft', '2026-12-18', 'codex', ['generate'], {}) is expected
        assert sum('--template' in call.args for call in runner.call_args_list) == attempts
