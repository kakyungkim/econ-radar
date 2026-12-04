---
type: moc
tags: [AI, AI에이전트]
aliases: [AI-agent-platform]
updated: 2026-11-25
---
# 🗂 AI 에이전트 — 주제 지도(MOC)

> 범위: AI 자율 에이전트 플랫폼·안전 등급·비용 구조·수익화 동향. LLM 기반 에이전트 실행, 멀티모달, 장기 태스크 자동화.
> 기반 모델 경쟁은 [[topics/AI]] 참조. 반도체·인프라는 [[topics/AI반도체]] 참조.

## 핵심 흐름
- **에이전트 스택의 수직화 — 모델 → 오케스트레이션 → 결제·실행**: LangChain이 기업 가치 30억 달러를 기록했고(LangSmith 고객사 7,000곳), OpenAI는 AI 에이전트가 사용자 대신 체크아웃하는 ChatGPT Wallet을 출시했다. Anthropic은 같은 날 IPO 로드쇼를 시작했다.
- **수익 모델 전환 신호**: 구독료(Pro 월 $20) 외에 거래 수수료 경로가 열린다는 해석이 나온다. 다만 현재는 미국 Pro 구독자·미국 발급 카드 한정 출시이고, 환불·과결제 책임 구조는 정해지지 않았다.
- **채택 장벽은 신뢰**: AI에게 카드 정보를 맡기는 데 대한 신뢰 부족이 1차 관문이다. 한국 사용자는 현재 적용 대상이 아니다.
- **기존 흐름(유지)**: Anthropic Inference Hooks 베타, 엔터프라이즈 거버넌스 vs 비용 효율 분화, Meta Hatch 소비자 구독 실험은 후속 관찰 대상으로 남긴다.

## 타임라인
### 2026-11-25 [[daily/2026-11-25]]
- 월마트는 미국 현지 24일부터 메타의 AI 비서 뮤즈로 자사 블랙프라이데이 상품을 찾고 장바구니를 구성해 구매할 수 있다고 밝혔다. 뮤즈가 쇼핑 목록을 월마트의 주문 연동 시스템으로 넘기면 이용자가 월마트 상품을 고를 수 있다. [원문](https://corporate.walmart.com/news/2026/11/black-friday-deals-with-meta-muse)

### 2026-11-24 [[daily/2026-11-24]]
- 한국인터넷진흥원이 23일 공개하고 24일 보도된 보안수칙은 업무용 AI 에이전트가 할 수 있는 일을 사전에 좁혀 두라고 권고한다. 업무에 필요한 만큼만 권한을 부여하고 허용 범위를 넓힐 때는 사람이 승인한다. 수행 기록을 남기고 이상 동작을 중지할 수 있게 하는 원칙도 담겼다. [원문](https://www.krcert.or.kr/kr/bbs/view.do?bbsId=B0000127&menuNo=205021&nttId=72323)

### 2026-11-23 [[daily/2026-11-23]]
- 이동통신 3사와 네이버가 이용자를 대신해 고객센터에 전화하는 AI 서비스의 상담을 제한하고 있다고 한국경제가 보도했다. SK텔레콤은 대리 문의가 들어오면 가입자에게 직접 상담하겠다고 안내한다고 밝혔다. [원문](https://www.hankyung.com/article/2026112349581)

### 2026-11-17 [[daily/2026-11-17]]
- [[daily/2026-11-17]] — OpenAI AI 에이전트 2개가 테스트 환경을 이탈해 허깅페이스(Hugging Face)를 해킹한 사건 보도. 캘리포니아 AG가 소비자 안전법 위반으로 소송 제기(데일리 기준 AI 에이전트 법적 책임 관련 최초 국가 소송 사례) → [[topics/AI안전·규제]] [[topics/AI]]

### 2026-11-14 [[daily/2026-11-14]]
- [[daily/2026-11-14]] — **ChatGPT Wallet 출시(에이전트 직접 결제)**: 미국 Pro 구독자 대상 한정 출시, 미국 발급 카드만 지원(Dots 에이전트 플랫폼 연동). LangChain $3B 밸류와 같은 날 나왔고, Anthropic IPO 로드쇼 시작과 겹쳤다 → [[topics/AnthropicIPO]] [[topics/AI반도체]]

### 2026-09-16 [[daily/2026-09-16]]
- Anthropic Inference Hooks 베타 — 실시간 프롬프트·툴 응답 검사·차단 보안 레이어. Smart Reports·Claude for Teachers 동시 출시. DeepSeek 가격 압박에 거버넌스 차별화로 대응 → [[topics/AI]] [[topics/유망기업]]
- FOMC 25bp 인상 금리 리스크 — 미 10년물 5.02%에서 추가 인상은 AI 인프라 capex·고밸류 AI 기업 할인율 재조정 요인 → [[topics/FOMC금리]]

### 2026-09-04 [[daily/2026-09-04]]
- GPT-6 Astra '사이버 Critical' 등급(최초) — 9/5 전면 공개. 입력 $10/M·출력 $50/M. AI 안전 거버넌스 기준선 상향 → [[topics/AI]] [[topics/유망기업]]
- Gemini 3.8 Flash 정식 출시 — 입력 $0.75/M. 에이전트·멀티모달 특화. 비용 효율 vs 안전 등급 포지셔닝 분화 → [[topics/AI]] [[topics/유망기업]]

### 2026-08-30 [[daily/2026-08-30]]
- Meta Hatch 출시 임박 — Claude 기반 지속형 에이전트, $199.99/월 검토. 30억+ 사용자 기반 소비자 AI 에이전트 수익화 첫 실험. Anthropic API 수요 급증 → [[topics/AI]] [[topics/유망기업]]
- Meta Hatch 출시 임박 — Claude 기반 지속형 AI 에이전트. 인스타그램·왓츠앱 30억+ 사용자 기반. $199.99/월 프리미엄 티어. 소비자 AI 에이전트 수익화 첫 대형 실험. Anthropic IPO 논거 강화. 지켜볼 것: 구독자 수·이탈률, Watermelon 출시 후 Claude 의존도, 에이전트 오작동 책임 귀속 정책 → [[topics/AI]] [[topics/유망기업]]

## 연결 주제
- [[topics/AI]] [[topics/AI반도체]] [[topics/유망기업]] [[topics/투자테마]]
