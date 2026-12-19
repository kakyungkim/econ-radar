{{DATE}}의 {{PROVIDER}} 데일리 초안이 공통 검사에 실패했다. 이번 실행에서 이미 조사한 내용을 살려 누락과 오류만 보완한다. AGENTS.md와 scripts/prompts/daily-provider.md의 기준을 따른다. 기존 정상 파일을 다시 작성하지 않는다.

1. 다음 두 명령을 실행해 오류를 확인한다.
python3 scripts/validate_daily_contract.py {{DATE}} --provider {{PROVIDER}}
python3 scripts/check_daily_layout.py {{DATE}}
2. 실제 파일을 열어 본다. vault/daily/{{DATE}}.md 기사와 직접 원문 근거를 토대로 vault/raw/news-{{DATE}}.md 조사 노트, vault/analysis/market-{{DATE}}.md 시장 분석, vault/analysis/company-{{DATE}}.md 기업 분석 중 없거나 비어 있는 파일은 지금 작성한다. 전날 파일의 형식을 따르고 수치에 직접 출처를 남긴다. 원고의 형식 오류도 수정한다. 근거를 꾸며내지 않는다.
3. 다시 두 검사를 실행하여 모두 통과한 것을 확인한다. 스크립트, 실행 로그, git, 렌더링, 배포 작업은 건드리지 않는다. 최종 응답은 수정 파일과 확인 결과만 남긴다.
