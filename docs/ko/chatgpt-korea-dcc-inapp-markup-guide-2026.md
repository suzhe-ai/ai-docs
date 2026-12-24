# 한국 발급 카드 해외결제·DCC 차단 및 3DS 오류 기술 진단 가이드

> **문서 이전 안내:** 요금제 비교 및 구매 FAQ는 GitHub Pages([`ai-dev-setup-guide` 한국어 가이드](https://suzhe-ai.github.io/ai-dev-setup-guide/ko/chatgpt-korea-dcc-inapp-markup-guide-2026.html) 및 [`ai-pricing-index`](https://suzhe-ai.github.io/ai-pricing-index/nonbrand-ai-buying-faq-2026.html))로 이전되었습니다. 이 문서는 Stripe 결제 오류 및 OpenAI 계정 정책 기술 참고용입니다.

## 1. 주요 Stripe 결제 오류 원인

| 오류 신호 | 기술적 원인 | 점검 사항 |
| --- | --- | --- |
| 해외 원화 결제(DCC) 차단 | 카드사의 해외 원화 결제 차단 설정 충돌 | 반드시 현지 통화(USD) 기준으로 청구 여부 확인 |
| `incorrect_zip` / AVS 불일치 | 영문 청구지 우편번호와 발급사 등록 정보 불일치 | 발급사 등록 영문 주소/우편번호(ASCII) 정확히 입력 |
| `3DS2 / SCA` 인증 실패 | 브라우저 확장 프로그램 또는 프록시 분기로 ACS 팝업 차단 | 체크아웃 페이지에서 광고 차단기 비활성화 및 IP 고정 |

## 2. 관련 오픈소스 기술 문서

- **OpenAI Article 9106926:** 대화 기록, Memory, Projects는 계정 간 병합이 지원되지 않습니다.
- **27종 오류 코드 분류 (`ai-pricing-mcp`):** [27-Error Diagnostic Taxonomy](../error-codes-23-taxonomy.md) · [GitHub `ai-pricing-mcp`](https://github.com/suzhe-ai/ai-pricing-mcp)
