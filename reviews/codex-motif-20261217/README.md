# MOTIF 전수 검수 · 2026-12-17

5b5fa49에서 시작한 codex/motif-audit-20261217 검수본. [217장 수정 전후](CHANGES.md)에서 표제어 또는 카드 번호로 찾을 수 있어. 공개 배포 전이야.

|구간|검토한 카드|수정한 카드|
|---|---:|---:|
|1~14 핵심 다의어·구동사|324|44|
|15~26|1,255|64|
|27~43|1,063|47|
|44~60|1,048|62|
|합계|3,690|217|

1~14세트를 직접 읽고 나머지 세 구간은 각각 독립 검토한 뒤 수정 후보를 다시 대조했어. 한국어 뜻 충돌과 WordNet 후보도 참고했어. 철자 길이가 같아도 실제 문장, 뜻, 품사와 어미가 맞는지 보고 결정했어. 197개 표제어에서 예문 83개, 해석 144개, 해설 91개, 뜻 15개, 대사 5개를 손봤어. 한 카드의 여러 항목을 함께 고친 경우가 있어.

## 중점

- go ⑥, saving ①, stake ②에서 정답을 먼저 보여 주던 괄호를 걷어 냈어. kind와 likely는 접두사만 가리면 답이 되는 반대말을 뺐어.
- part ②는 자기 몫을 하는 do my part로, meet ②는 졸업 요건을 충족하는 meet the requirements로 바꿨어. average의 above와 below는 기준값을 포함하지 않아. trip은 발이 걸리는 동작과 넘어지는 결과를 나눴어.
- mark ②는 full marks와 a perfect score의 관계를, credit ③은 이수 학점을 알려 줘. hero ②는 주인공이 영웅일 필요가 없다는 점이 보이도록 바꿨어.
- hold on의 두 뜻 모두 기존에는 hang on을 입력하면 오답 1회와 따라쓰기로 넘어갔어. 해설을 게임이 인식하는 기존 표현으로 맞췄어. 대체어 안내를 받은 다음 목표 단어를 직접 써야 해. 원래 허용한 복수 정답과 철자 변형은 그대로야.
- 새 문장에 기존 대체 답이 들어가는지 다시 봤어. make up ③은 complete와 bring us to가 가능하도록 필요한 인원을 채우는 장면을 살렸어.
- 공통 카드 194장은 FABLE 원본에서 수정했어. 50세트는 pipeline/connections.json에서 고쳤어. FABLE 46세트의 복습 3장에도 반영되어 FABLE 화면에서는 197장이 바뀌어. MOTIF 전용은 23장이야.

## 사실 확인에 참고한 자료

- official ①의 캐나다 공용어는 [캐나다 정부](https://www.canada.ca/en/immigration-refugees-citizenship/services/settle-canada/language-skills.html), invent ①의 루이 브라유는 [미 의회도서관](https://www.loc.gov/nls/services-and-resources/informational-publications/about-braille/)을 참고했어.
- settlement ②의 ‘최초’는 1607년 북미의 영구 **잉글랜드** 정착지에 한정했어. [제임스타운 국립사적지](https://www.nps.gov/jame/learn/historyculture/a-short-history-of-jamestown.htm)에서 확인했어. induction ②는 [영국 왕립연구소 연표](https://www.rigb.org/explore-science/explore/collection/history-research-ri)에서 패러데이의 1831년 전자기 유도 발견을 확인했어.

## 검증과 한계

- 변경 전후 게임 DATA를 비교했어. MOTIF 3,690장과 FABLE 8,497장의 순서, 표제어, 뜻 번호, 허용 답, 발음, 저장 ID가 유지됐어. 게임 코드는 변경하지 않았어.
- [크롬 자동 플레이](play.cjs)는 390×844 화면에서 소리를 끄고 정답을 입력해 522개 연습을 모두 끝냈어. [결과](play.json)에 표시 누락과 페이지 오류가 없어. 실제 음질과 아이폰에서의 가독성은 이번 테스트에 포함되지 않아.
- [대체어 검사](alternatives.cjs)는 해설에서 추출되는 같은 길이의 대체어 중 기존 정답과 철자 변형을 제외하고, 공백을 뺀 형태도 입력해 안내 후 표제어로 통과하는지 확인해. MOTIF 359장 433회에서 398장 497회로 늘었고 FABLE도 712장 828회 통과했어. 영어에서 성립하는 모든 유의어를 자동으로 알아낸다는 뜻은 아니야.
- MOTIF deepcheck A1·A2·A3·A5·A6·A7·A8 모두 0건. FABLE 별도 검사에는 수정 대상 밖 해설 길이 8건(ever, whether, according, brother, forget, excited, pence, burnt)과 예상 읽기 시간 1건(kinda)이 남아 있어.
- 원본 재조립, MOTIF 표시·구동사, 발음 효과 표, 인덱스 수치, 공통 엔진 동기화, 카드 검색·저장, 발음 다시 듣기 테스트를 통과했어. 7~14세트 추가분이 포함된 브랜치이므로 병합할 때 5b5fa49를 포함해 줘.
