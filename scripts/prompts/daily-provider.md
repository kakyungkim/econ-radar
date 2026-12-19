# econ-radar 날짜별 생성 작업

대상 날짜: `{{DATE}}`
선택 제공자: `{{PROVIDER}}`

1. `AGENTS.md`와 `.agents/skills/econ-radar-daily-orchestrator/SKILL.md`를 전부 읽고 따른다.
2. `vault/raw/feed-{{DATE}}.json`과 `.md`, 직전 3일 데일리, 관련 주제 문서, `vault/_meta/recent-headlines.md`를 읽는다. recent-headlines에 있는 사건은 새 전개가 있을 때만 "후속"으로 짧게 다룬다.
3. 필요한 최신 사실은 웹에서 직접 확인하되 신뢰할 수 있는 원문 링크를 남긴다.
4. 다음 필수 파일을 완성한다: `vault/raw/news-{{DATE}}.md`, `vault/analysis/market-{{DATE}}.md`, `vault/analysis/company-{{DATE}}.md`, `vault/daily/{{DATE}}.md`.
5. 지식 노트를 갱신한다(데일리를 다 쓴 뒤).
   - 데일리 핵심 항목마다 관련 `vault/topics/*.md`(기존 파일 우선)를 찾아 `## 타임라인` 맨 위에 기존 형식대로 `### {{DATE}} [[daily/{{DATE}}]]` 블록과 한두 줄 요약, 관련 주제 링크(`→ [[topics/...]]`)를 넣고 frontmatter `updated`를 `{{DATE}}`로 바꾼다. 흐름이 바뀌었으면 타임라인 위 요약 불릿도 고친다.
   - 새 주제 파일은 기존 파일로 담을 수 없을 때만 같은 frontmatter 형식으로 만든다.
   - `vault/_meta/recent-headlines.md`에 `## {{DATE}}` 블록(핵심 5개, 후속이면 `[후속]`)을 맨 위에 추가하고 최근 7일치만 남긴다.
6. 날짜별 사실만 사용하고 과거 기사를 당일 신규 사건처럼 쓰지 않는다.
7. `scripts/render_html.py`, git, deploy.sh, 텔레그램, Buttondown은 실행하지 않는다. 바깥 파이프라인이 담당한다.
8. 최종 응답에는 만든 파일, 확인한 핵심 수치, 확인 불가 항목만 간결히 보고한다.

완료 전에 반드시 아래 순서로 원고 양식을 확인하고 검사에 실패하면 직접 수정한 뒤 다시 검사한다.
- 직전 발행호의 실제 Markdown을 열어 같은 섹션과 순서를 사용한다. 제목과 부제 다음에 단독 행 **At a Glance** 를 쓰고 빈 줄 없이 바로 다음 줄부터 요약 네 줄을 쓴다.
- 빈 줄 다음에 정확히 ## Today's Top 5 를 쓴다. 각 기사의 제목은 ### 1. 제목 부터 ### 5. 제목 형식이다. 기사마다 본문과 콜아웃을 쓰고 마지막에 출처: [기관명](직접 원문 URL) 형식으로 근거를 적는다.
- ## 🗣 Today's Topic — 제목, ## 🗽 Business English, # Deep Dive 및 주제별 하위 섹션, ## 🙋 Demand, ## 💰 Investment, ## 🚀 Companies to Watch, ## Threads to Follow, ## Sources까지 빠짐없이 작성한다.
- 아래 검사는 원고를 읽기만 한다. HTML 생성이나 발송은 하지 않는다. 터미널 사용이 가능한 경우 반드시 실행한다. 실행할 수 없으면 위 항목을 직접 대조한다.

```sh
python3 scripts/check_daily_layout.py {{DATE}}
```
마지막으로 아래 명령으로 필수 4개 파일이 실제 저장됐는지 확인한다. 하나라도 누락됐으면 완성하고 재검사한다.
```sh
wc -c vault/raw/news-{{DATE}}.md vault/analysis/market-{{DATE}}.md vault/analysis/company-{{DATE}}.md vault/daily/{{DATE}}.md
```
