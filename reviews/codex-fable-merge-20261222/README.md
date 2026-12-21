# FABLE 중복 정리와 용례 교체

[지난 제안](../codex-fable-reading-20261221/README.md)을 영신이 승인했다. [2e57b60부터 07ffd08까지](https://github.com/esqsoy/vocagoyang/compare/2e57b60...07ffd08) 검수 브랜치에 반영했다. 공개 배포 전이다.

|교재|표제어|카드|연습|
|---|---:|---:|---:|
|FABLE|6,203 → 6,202|8,506 → 8,504|781 유지|
|MOTIF|1,677 유지|3,690 → 3,689|522 유지|

## 통합과 판정

- 26세트 명사 pant가 빠졌다. 15세트 pants로 바지를 배우고 26세트에서는 “In the heat, dogs **pant** with their tongues out.”으로 헐떡이다만 익힌다. MOTIF 41세트에서도 동사와 그 의미꼴만 남겼다.
- 20세트 backwards를 21세트 backward 부사에 통합했다. FABLE 21·47세트와 MOTIF 36세트에서 부사는 두 철자를 받는다. “He took a **backward** step.”에서 backwards를 넣으면 오답이다. 8세트 memory와 14세트 cap의 문장 속 backwards는 유지했다.

## 새 용례

|카드|기존 문장|새 문장과 해석|
|---|---|---|
|11세트 towards|The boat sailed towards the island.|The money will go **towards** new books. 그 돈은 새 책을 사는 데 쓰일 거야.|
|24세트 ad|That ad for the new phone is everywhere.|You can skip the **ad** after five seconds. 5초 후에 광고를 건너뛸 수 있어.|
|40세트 upwards|The smoke went upwards into the gray sky.|The repairs cost **upwards** of $500. 수리비가 500달러 이상 들었어.|

23세트의 방향, 18세트의 새 전화기 광고, 41세트의 상승과 각각 구별했다. skip은 29세트에서 배우지만 영상 광고를 건너뛰는 익숙한 장면이고 해석에서 풀린다. [towards의 용도](https://dictionary.cambridge.org/us/grammar/british-grammar/towards-or-toward)와 [upwards of의 수량](https://dictionary.cambridge.org/us/dictionary/english/upwards-of)은 각각 toward와 upward도 받는다.

[읽기 페이지 FABLE](fable.html) · [MOTIF](motif.html). 페이지는 같은 뜻 번호끼리 비교하므로 기존 pant ① 자리에 동사가 보인다. 실제로는 ② 동사를 유지하고 표시 번호만 바꿨다. 삭제된 카드와 47세트 허용 답 변경은 위 목록을 기준으로 본다.

## 이전 기록과 검증

- [재현 검사](verify.cjs)는 기준 커밋의 게임으로 저장한 기록을 현행 스크립트로 읽는다. FABLE 8,504장과 MOTIF 3,689장의 남은 ID·순서·연습 위치·품사가 유지됐다. 관련 연습의 기존 완료와 이어하기, 허용 답과 형용사 오답 따라쓰기를 확인했다.
- FABLE에 저장한 옛 바지·backwards는 pants·backward 부사로 연결된다. 이미 양쪽을 담았다면 한 장으로 보인다. 다른 세트의 완료로 옮기지는 않는다. MOTIF에는 대체할 pants가 없어 옛 명사 참조는 숨긴다. 두 책 모두 동사의 저장 ID는 ② 때와 같다.
- 저작 원본 8개와 DATA의 역복원을 검증했다. Chrome 390px에서 두 책 모두 정답 문장 3줄, 문제 4줄 초과 0건이다. 앞당김 두 단어 이상 0건. 게임 밖 pence·kinda의 기존 경고를 제외하고 deepcheck 통과. 중의성 검사의 rearward는 알파벳 역순에 맞지 않고 advertising은 칸 수가 다르다.
- session, motif, note-alternative, saved-cards, storage-guard, reading-pause, index-stats, card-search, record-transfer, placement-regrouping 통과. 시험 책 조립과 엔진 동기화, 모아둔 카드·IPA·인덱스 빌드 검사도 통과했다. Windows에서 python3 호출은 같은 Python 3인 python으로 연결했다.
- 공통 저장 코드 재생성으로 7개 HTML이 바뀌었다. TOEFL 22세트와 GRE 10세트는 지난 temporal 추가 뒤 발음기호가 달라진 부분을 조립 규칙에 따라 FABLE의 /ˈtɛmpɚəl/로 맞췄다. 두 책의 다른 카드와 마더텅·EBS·TOEIC 카드 데이터는 그대로다. 실기 음성과 학생 플레이는 별도다.
