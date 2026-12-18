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
