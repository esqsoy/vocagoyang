# 보카고양 직검수 · 2026-12-08

**후속 반영 완료**　[최종 161장 전후 비교](APPLIED.md) · [시험 과정 원장](exam-changes.json) · [FABLE 재실행](after-play.json) · [시험 과정 재실행](after-courses.json). 아래는 적용 전 보고서다. 기존 validate.py와 alternatives-repro.cjs는 d0c36a7에서 실행한다. 적용 후에는 `node pipeline/tests/content-20261208.test.cjs`로 검사한다.

FABLE 제안 143장에 46세트 qualify 복습도 연동됐다. 47~50세트의 predictable, of, in contrast to, come into play, rule out, turn into는 길이 기준에 맞게 다듬었다. 토익에서는 designate·affiliate·projection에 빈칸 기준 안내를 적용했다. concession·safeguard·exclusion은 뜻이 갈리므로 상황을 구체화해 종전의 포괄적인 대체 안내를 거뒀다. 목표어를 입력해야 통과하는 규칙은 같다.

**가장 먼저 고칠 것은 해설을 믿고 쓴 학생이 오답을 받는 15장이다.** 그다음은 빈칸을 채우기 전에는 뜻이 갈리거나, 채운 뒤에도 무엇을 말하는지 안 보이는 예문이다. 완주를 막는 문제는 이번 경로에서 발견하지 못했다.

[51세트 예문·해설 전후 비교](EXAMPLES.md) · [FABLE 작업용 143장](review.json) · [토익·토플·GRE 추가 제안](EXAMS.md) · [15건의 판정 전후](repro.json)

## 학생이 부딪히는 순서

1. **문제가 답을 준다.** 0세트 ten은 뒤에 정답 철자가 보인다. ten out of 10으로 바꾸면 학원 농담이 남는다. painter는 painting 대신 하얀 벽을 파랗게 칠할 사람을 고용한 장면이 낫다.
2. **문법 하나가 두 가지로 읽힌다.** 18세트 Our school has relaxed rules about hairstyles.에서 has relaxed가 ‘규정을 완화했다’라는 현재완료로도 읽힌다. Our school’s rules about clothing are quite relaxed.로 바꾸면 이번 뜻인 ‘느슨한’이 선명해진다. 5세트 at five는 나이와 시각, 13세트 return it은 환불할 물건과 영수증이 겹친다.
3. **맞는 영어를 썼는데 따라쓰기로 간다.** 17세트 We ____ed for the lost keys all morning.에 look을 쓰면 looked for가 된다. 해설이 look for를 통째로 안내 대상으로 넘겨 look 단독은 놓친다. 같은 길이의 heat/warm, bore/drag, monitor/display도 있다. [재현 코드](alternatives-repro.cjs)에서 원본과 해설만 바꾼 경우를 비교했다. 목표어를 직접 쳐야 넘어가는 원칙은 유지한다.
4. **해설이 문법적 대체와 뜻의 일치를 섞는다.** 34세트 the faculty of speech를 설명할 때는 the ability to speak까지 보여 주자. 29세트 resign as head coach는 단순히 떠났다는 depart와 구별된다. 32세트 reportedly는 전언을 명시한다. apparently만으로는 출처를 알 수 없다.
5. **맞혀도 개념이 남지 않는다.** 45세트 factorial은 숙제에 계승이 많았다는 말보다 4 × 3 × 2 × 1 = 24가 좋다. 31세트 gross는 공제 전후 금액을 같은 문장에 둔다. 현행 GDP 설명은 영어에 가치라는 말이 빠지고 해석에만 들어 있다. [IMF 설명](https://www.imf.org/en/Publications/fandd/issues/Series/Back-to-Basics/gross-domestic-product-gdp). 45·46세트 with one qualification은 단서의 실제 내용까지 쓴다.
6. **끝부분은 이미 좋은 결합을 지킨다.** 49세트 by noon, by two points, by the hour처럼 짧게 바뀌는 예문은 그대로 두자. 50세트 pay off도 주어가 노력인지, 목적어가 빚인지로 두 뜻이 분명하다. 반면 These facts rule out that possibility.는 양쪽 모두 문장 밖을 가리킨다. 불이 켜져 있어 정전을 배제하는 상황을 제안했다.

## 먼저 볼 카드

- **P2 27장**은 오답 안내 9장과 해석·문법·사실 전달에 혼선이 큰 18장이다. P2는 편집 순서다. 27장이 모두 문법 오류인 것은 아니다.
- **P3 116장**은 선택적 개선이다. 짧은 구어체를 두 문장으로 끊은 제안도 포함한다. 특히 구두점만 바꾸는 항목은 뒤로 미뤄도 된다.
- 총 143장 중 영어 예문 120장, 번역 100장, 해설 35장, 뜻 1장에 변경안이 있다. 항목끼리 겹친다. 26세트 ethnic은 Opus가 이전에 뜻을 유지하기로 한 점을 감안해 **별도 판단**을 권한다. 같은 문장에서 racial이 문법적으로 가능해도 가리키는 범주는 달라진다.
- 빈칸의 입력 단위를 기준으로 본다. FABLE에서 재현한 조합은 degree/extent, heat/warm, hunt/look, expense/cost, adjust/adapt, bore/drag, compensate/make up, reliability/consistency, monitor/display다. 토익 6건은 [별지](EXAMS.md)에 있다. **오답 없이 안내한 뒤 표제어를 재입력**하는 기존 동작을 확인했다. 토익의 보험 면책처럼 서로 뜻이 다른 경우는 예문과 해설을 먼저 좁힌다. 기계적으로 안내 대상을 늘리지 않는다.
- 편집 전에 기존 안내 목록과 변경 후 목록을 비교한다. 예컨대 resign/depart와 faculty/ability는 맞지 않는 안내를 의도적으로 거두는 안이다. 다른 표현의 과거형이나 복수형을 빈칸에 무조건 붙이지 않는다. 해설을 바꿀 때 해당 입력도 같이 테스트한다.

## 범위와 재현

기준은 main `baa8353`. [공개 HTML 해시](public-source.json)는 줄바꿈만 통일해 인덱스와 게임 6개 모두 일치했다. Opus의 `7bba663`에서 달라진 FABLE 카드 68장은 공개본과 분리해 대조했다. 제안한 143장의 원본은 두 버전에서 같다. 게임 원본·생성물·학생 기록은 변경하지 않았다.

|과정|카드|연습|
|---|---:|---:|
|FABLE 전체|8,497|780|
|마더텅 전체|6,498|521|
|EBS|597|48|
|토익 전체|2,257|211|
|토플 전체|2,258|210|
|GRE 전체|1,088|86|
|합계|21,195|1,856|

- [FABLE 실행](play.cjs)과 [결과](play.json) · Windows Chrome 390×844, 별도 저장소, 음소거·동작 줄이기, 외부 요청 차단. 첫 연습을 열고 실제 입력 이벤트로 정답을 넣었다. 다음 카드 함수를 호출하고 연습 사이엔 다음 버튼을 눌렀다. 도장 51개, 6,198단어 완주증, 다시 로드한 뒤 780/780과 도장 51개 유지. 검사한 정답 요소 누락·문서 가로 넘침·페이지 예외는 0건.
- [다른 과정 실행](courses.cjs)과 [결과](courses.json) · 인자 `toeic toefl gre ebs2027 ksat2027`. 각 연습을 차례로 직접 열어 표제어를 끝까지 입력하고 클리어 수를 확인했다. 별도 엔딩까지 본 과정은 FABLE이다. 두 스크립트는 Playwright를 사용한다. 필요하면 PLAYWRIGHT_MODULE과 PW_CHROMIUM을 지정한다.
- [추가 검사](checks.json) · 세션 9,360회, 키보드·따라쓰기, 검색·저장, 기록 이동, 정답 터치 재생과 예외 음원 로직 등을 확인했다. 힌트를 두 번 호출해 them에서 t 한 글자와 힌트 1회, 저장소 복원 뒤 0세트 세 번째 연습을 확인했다. 기기별 음질·실시간 타이밍·iPhone Safari 확인은 제외했다. 정답 프로그램 입력은 학생처럼 한 글자씩 풀며 듣는 검수와 차이가 있다.
- 내용 검토는 FABLE 0~25세트 4,420장과 26~50세트 4,077장의 영어 예문을 나눠 읽고 위험 문장과 교체 후보의 뜻·번역·해설을 대조했다. 다른 과정은 내용 표본 검토다. 모든 해설의 어원·역사·발음에 대한 독립 검증은 하지 않았다.
- 저장소 루트에서 `python -B -X utf8 reviews/codex-20261208/validate.py`로 원문 일치와 제안 검사, `node reviews/codex-20261208/alternatives-repro.cjs`로 안내 동작을 재현한다. 제안 143장 경고 0건. 순서 검사는 도구 적용 범위인 0~45세트만 실행했다. 원본 exaudit의 목록 밖 낱말 11종은 자동 오류로 세지 않았다.
- JSON의 set, word, si, sourceExercise1(1부터), index0(0부터), original로 대조하고 fields만 원본에 반영할 수 있다. sourceExercise1은 분할 전 위치다. 카드 추가·삭제나 점수 규칙 변경은 없다. 이 검수 기록에는 게임 패치가 없다.
