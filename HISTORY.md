# 구 장부 · 2026-12-17까지

**과거에 무엇을 왜 해 봤는지 찾는 곳이다.** 지금 무엇을 할지는 [신장부](PRINCIPLES.md)와 [인수인계](HANDOFF.md)에서 본다. [12월 18일 이후의 변경 경위](WORK_LOG.md)는 새 일지에 이어 간다.

아래 링크는 모두 개편 직전 [저장소 전체](https://github.com/esqsoy/vocagoyang/tree/5321c026c32d2cbf338acabe28378d896f2a50a7)에 고정했다. 문구·실패·반론·당시 미정 사항·보고서와 그때의 상대 경로가 함께 남는다. 현재 규칙을 검색할 때 옛 문장이 한꺼번에 걸리지 않도록 본문을 중복 저장하지 않는다.

## 어디에서 무엇을 찾나

| 기억을 찾는 질문 | 당시 원문 | 현재 기준 |
|---|---|---|
| 누가 언제 어떤 시행착오를 겪었나 | [전체 작업 기록 2,459줄](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/WORK_LOG.md) · [당시 인수인계](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/HANDOFF.md) | [현재 상태](HANDOFF.md) |
| 왜 이 원칙을 세웠나 | [원칙과 이유](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/PRINCIPLES.md) · [당시 작업 지침](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/AGENTS.md) | [신장부](PRINCIPLES.md) |
| 무엇을 채택하고 무엇을 접었나 | [어휘·문법·어원·사전·시험 계획](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/WORK_PLAN.md) · [시험 구현](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/pipeline/exam/README.md) | [과정별 범위](WORK_PLAN.md#과정별-범위) |
| 화면·발음·축하·기록을 왜 이렇게 만들었나 | [상세 연출과 입력 명세](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/UI_STANDARD.md) · [조립 기록](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/pipeline/README.md) | [화면 표준](UI_STANDARD.md) |
| 왜 의미꼴을 갈랐나 | [MOTIF 합의와 사례](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/pipeline/motif/README.md) · [연구·선정과 반론](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/PRINCIPLES.md#16-motif-단어의-의미꼴은-한-문장으로) | [작성 기준](pipeline/motif/README.md) |
| 다른 게임과 무엇을 나눴나 | [시리즈 지도](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/SERIES.md) · [공유 표](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/SHARED.md) | [현재 공유 표](SHARED.md) |
| 그때 학생이 실제로 쓰던 버전은 무엇인가 | [배포 원장](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/DEPLOYMENT.md) | [전체 배포 이력](DEPLOYMENT.md) |

## 결론이 달라진 이유를 찾는 예

- **동의어**　아는 단어로 통과하면 새 표현을 연습하지 않는다. 반대로 자연스러운 영어를 틀렸다고 하면 학생이 영어 감각을 의심한다. [두 문제를 따로 다룬 과정](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/PRINCIPLES.md#3-빈칸-중의성-맞는-영어를-치고-틀리게-하지-않는다)을 남겼다.
- **예문과 고양이**　0세트에 학원 이야기가 연이어 들어가자 짧은 단어가 묻혔다. [예문 소재를 줄인 계기](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/PRINCIPLES.md#2-10-예문-소재-개드립study1영신초이일산고양시고양고양이)와 [고양이 말투](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/PRINCIPLES.md#1-고양고양이-이-게임의-소금)를 함께 보면 예문에서 덜어 낸 재미를 왜 대사에 살렸는지 알 수 있다.
- **읽을 시간**　왜 기다려야 하는지가 빠지자 맞힌 학생이 설명을 읽는 시간을 줄이는 일이 생겼다. [당시 기록](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/PRINCIPLES.md#5-해설-읽을-시간)에 계산 근거가 있다.
- **MOTIF**　검토자가 다른 뜻끼리 더 잘 연결하려다 꼬리줄을 카드별로 바꾸면 반복 학습의 고리가 끊긴다. [12월 11일 검토와 답장](https://github.com/esqsoy/vocagoyang/blob/5321c026c32d2cbf338acabe28378d896f2a50a7/reviews/codex-motif-20261211/README.md)이 그 경계를 보여 준다.

## 오프라인에서 원문 찾기

전체 Git 이력이 있는 사본에서는 브랜치를 바꾸지 않고 읽는다. 파일 이름을 바꾸면 해당 문서도 같은 시점으로 볼 수 있다.

```sh
git show 5321c02:WORK_LOG.md
git show 5321c02:PRINCIPLES.md
git log --oneline -- PRINCIPLES.md
```

이전 문서에 있는 숫자·기한은 그 시점의 기록이다. 옛 글에서 빠진 근거를 발견하면 근거만 확인해 현재 담당 문서에 보충한다.

이후 큰 개편도 같은 방식으로 개편 직전 커밋과 문서 위치를 여기에 한 번 남긴다. 작은 변경은 일지와 Git 이력으로 충분하다.
