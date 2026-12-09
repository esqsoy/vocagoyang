# MOTIF 블라인드 재도출 (톨킨, A3)

MOTIF = 뜻이 여럿인 영어 단어마다 의미 영역을 담는 한국어 정의 문장(보카고양 FABLE 안의 단어장, 한국 중고생). 학생은 카드마다 같은 MOTIF 문장을 보고, 이 카드의 뜻이 MOTIF의 어느 성분에서 나오는지 알아보게 된다. 그게 되는지 **답을 가리고** 시험한다(보고서 `/home/user/vocagoyang/reports/MOTIF 핵심 의미 연구 자료.md` 8-6 A3·A5·A6). 너는 이 MOTIF를 쓰지 않았다. 쓴 팀원의 풀이나 다른 초안 파일(drafts 폴더, scratchpad의 out-*.json, a3-key.json)은 **열지 마라**.

입력: 같은 폴더 `a3-input.json` — 단어마다 `motifs`(MOTIF 문장, 둘 이상이면 갈래 Ⅰ Ⅱ)와 `sentences`(그 단어가 쓰인 문장들, 섞여 있음, 번호 n).

## 단어마다
문장마다:
1. `meaning`: 이 문장에서 그 단어의 뜻(한국어, 사전 뜻 줄처럼 짧게).
2. `lit`: MOTIF 문장에서 이 뜻을 낳는 성분(문장 속 글자 그대로의 연속 부분). 갈래가 있으면 어느 갈래(Ⅰ/Ⅱ)인지도.
3. `path`: `direct`(그 성분에서 바로 닿음) / `via:n`(다른 문장 n의 뜻을 거쳐서 닿음) / `stuck`(MOTIF로 이 뜻에 닿지 못함: 역사 지식이 있어야 하거나, 굳은 표현·가벼운 동사이거나, 억지 연결).
4. `note`: stuck이면 왜, via면 어떤 다리, direct라도 학생이 헷갈릴 만하면 한 줄.
그리고 단어마다:
- `overbroad`: 이 MOTIF가 이웃 단어(예: cast↔throw, hold↔keep, put↔set, draw↔pull, over↔above, through↔across, take↔get)에도 똑같이 맞아서 구별이 안 되는지, 그리고 한국어로는 되는데 영어로는 안 되는 오용을 부추기는지(예: *cast a question). 한 줄.
- `split`: 이 단어는 갈래(MOTIF 둘)로 나눠야 하는지, 지금 갈래가 맞는지. 한 줄과 판단(keep/split/merge).
- `motif_ok`: 문장이 구체 장면인지, 너무 넓거나 좁은지, 기초어인지. 한 줄과 더 나은 문장 제안(있으면).

솔직하게 판단하라. stuck을 숨기지 마라(억지 연결은 학생에게 해롭다).

결과: 같은 폴더 `out-a3.json` 하나: `[{word, sentences:[{n, meaning, lit, path, note}], overbroad, split, motif_ok}]`. 마지막 답은 짧게: stuck 수와 단어, split 권하는 단어, 문장을 바꾸자는 단어. 저장소는 읽기만 한다.
