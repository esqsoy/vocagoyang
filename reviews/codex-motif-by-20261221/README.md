# by는 언제 ‘곁’에서 멀어질까

2026-12-21 · 검수 기준 b0a0db7 · 전치사 연구 1차 시안. 공개 게임과 카드 원본은 그대로다.

[수업용 10쌍](by.html) · [검증 전 고정한 가설](PROTOCOL.md) · [전체 용례와 판정](evidence.tsv) · [자료 대조 코드](check.py) · [다음 FABLE 회의 자료](FABLE.md)

## 먼저 보여 주고 싶은 장면

> The flight was delayed **by fog**.<br>
> The flight was delayed **by two hours**.

안개는 지연을 일으켰다. 두 시간은 예정과 실제의 차이다. **Fog delayed the flight by two hours.**로 바꾸면 안개는 주어로 가고 시간 차이는 그 자리에 남는다. 기계적으로 ‘수동태 뒤 by는 ~에 의해’라고 읽은 학생도 어느 부분을 잘못 읽었는지 확인할 수 있다.

한 문장에 단서를 둘만 남긴다면 **앞에서는 무슨 일이 벌어졌나, 뒤에서는 무엇을 덧붙이나**를 본다. ‘두 시간’도 지연된 폭인지 회의가 지속된 길이인지 앞말에 따라 달라진다.

## 지금의 의미꼴과 한계

MOTIF 20세트의 ‘곁에 있는 것의 힘으로’는 ① 위치와 ② 수단, ④ 행위 주체를 한 줄에 담는다. ③ 기한은 ‘곁에 있는’이 강조된다. 금요일의 곁이면 목요일과 토요일이 모두 떠오른다. 현재 카드의 보충 문구와 해설은 정확하다. **의미꼴만 남겼을 때 기한의 방향을 살리지 못한다**는 게 문제다.

‘기준을 세운다’ 한 줄로 묶는 대안도 보류한다. by date는 잘 풀리지만 by the door를 at the door와 구별하기 어렵고, a song by Mina에서 기준이 왜 작곡자나 가수가 되는지 알려 주지 않는다.

### MOTIF 20세트 네 장에 먼저 시험할 안

|뜻|시안|예문에서 확인할 지점|
|---|---|---|
|① 옆|Ⅰ 바로 곁에 자리를 잡다|sit by me는 내 옆자리다. 움직이면 walk by the gate처럼 그 곁을 지난다.|
|② 수단|Ⅱ 일이 이뤄진 길을 거슬러 짚다|학교까지 어떻게 왔나. 지하철을 타고 왔다.|
|③ 기한|Ⅲ 그때면 이미 이루어져 있다|Finish this by Friday. 금요일을 지나지 않는다. 금요일에 끝내도 된다.|
|④ 작용 주체|Ⅱ 일이 이뤄진 길을 거슬러 짚다|창문을 깬 것이 무엇인가. 바람이 깼다.|

Ⅱ는 아직 가설이다. 지하철은 이용한 수단이고 바람은 유리창을 깬 원인이다. ‘길’이 둘을 구별해 주지는 않는다. **행동을 어떻게 했나**와 **무엇이 그 결과를 냈나**로 구별하는 편이 나을 수 있다. 이 구별을 지우고 한 줄로 합쳐도 되는지는 아직 확인되지 않았다. Ⅲ의 ‘이미’도 ‘전날까지’라고 좁게 읽으면 실패다. 이때 ‘늦어도 그때까지’와 비교한다.

FABLE 49세트의 변화량·차이와 단위·판정 기준은 별도로 시도한다. ‘눈금’이라는 소재로 연결할 수 있다. price fell **by $3**는 두 눈금 사이의 간격을 재고, paid **by the hour**는 한 눈금을 정해 시급을 계산한다. sort **by date**는 날짜를 잣대로 삼는다. 계산의 단위와 변화량을 섞지 않는지 먼저 보고, 20세트에 다른 갈래 줄을 한꺼번에 늘리지 않는다.

## 수록 자료를 어디까지 설명하나

설계에는 FABLE 162장과 MOTIF 74장을 썼다. 중복을 빼면 162문장이다. [검토 기준](PROTOCOL.md)을 커밋 a53366a에 고정하고 나서 TOEIC 92장, TOEFL 95장, GRE 52장의 문장을 열어 편집자가 각각 읽었다. 검증용 239문장 중 세 문장에는 by가 두 번 나와 242건이다. 앞선 대화에서 다룬 FABLE 49세트는 검증 건수에 넣지 않았다.

|관계|설계|다른 세 책|가까운 말과 대조|
|---|---:|---:|---|
|P 곁과 통과|18|7|by the gate / near the gate / walk past the gate|
|M 방법·통로|43|88|by turning the key / with the key|
|A 작용 주체·출처|35|58|a story by Mina / a story about Mina|
|T 기한·기준 시점|15|25|by six / at six / until six|
|D 변화량·차이|14|19|fell by three / fell to three|
|R 잣대·단위|15|8|paid by the hour / worked for an hour|
|? 해석이 겹치거나 불분명|5|18|by a laser는 작동 주체와 수단이 겹친다.|
|X 표현·특정 결합·기타|17|19|by day, by virtue of, live by, bit by bit 등|
|합계|162|242||

기존 의미꼴에 유리하게 P·M·A를 모두 인정하면 153건이다. T·D·R의 52건을 따로 분류하면 205건을 가리킬 수 있다. **153→205는 설명할 항목을 늘렸을 때의 분류 범위다.** 현재 by 카드가 이미 설명하는 기한 25건도 52건 안에 있다. 이 숫자를 새 문구가 더 잘 가르쳤다는 증거로 쓰지 않는다. Ⅱ를 한 문장으로 가르칠지 두 장면으로 나눌지도 이 표로는 결정할 수 없다.

[판정표](evidence.tsv)에는 문장, 카드 출처, 문장 안에서 몇 번째 by인지, 경계 사례의 이유가 있다. F와 H는 설계 자료와 검증 자료다. by가 카드의 정답이 아니어도 포함한다. note의 -는 별도 메모가 없는 경우다. 빈칸에 en을 끼운 문자열을 비교하므로 앱의 대문자 처리까지 재현한 값은 아니다. 같은 틀의 문장들은 여전히 남는다. 독립 평정이나 일반 영어의 빈도 표본이 아니다. 전체 이력이 있는 저장소에서 `python reviews/codex-motif-by-20261221/check.py`로 카드 대조 및 집계를 재현한다. 사람의 분류를 코드가 대신하지 않는다.

### 남겨 둘 반례

- **H108·H162**　hunt by day를 ‘낮까지 사냥한다’고 읽으면 틀린다. by day는 낮에 하는 활동이다. by noon과 대조한다. [Cambridge Learner’s Dictionary](https://dictionary.cambridge.org/dictionary/learner-english/by)
- **H051·H171**　sent by messenger, moved by strings or by hand는 전달자·작동 수단과 주체의 경계가 흐리다. by 다음에 사람이 온다는 사실만으로 행위자를 확정하지 않는다.
- **H095·H103**　categorize objects by shape는 분류 기준이 보인다. identify a mineral by its color는 식별 기준과 방법이 겹친다.
- **H024·H191·H221**　stop by, live by, stand by는 전체 표현을 본다. stand by the party는 정당 옆에 서 있는 장면에서 끝나지 않는다.
- **F038·F060**　divide와 multiply 모두 by를 쓴다. 계산을 결정하는 단서는 동사다. 사전에 있는 가로×세로, 신체 일부를 잡는 표현, by의 부사 용법도 표본에 없는 쓰임까지 이 여섯 칸에 억지로 밀어 넣지 않는다.

## 어떤 자료에서 무엇을 가져왔나

- [Cambridge English Grammar Today](https://dictionary.cambridge.org/us/grammar/british-grammar/by)와 [until](https://dictionary.cambridge.org/grammar/british-grammar/until)은 공간, 수단, 기한, 작용 주체 및 지속의 대비에, [Collins](https://www.collinsdictionary.com/dictionary/english/By)는 저자, 신체 일부, 치수, 반복 표현과 의미별 용례 대조에 썼다.
- [Rhee, Proximity in Space and Mind](https://srhee.net/NFUpload/nfupload_down.php?name=183.pdf&tmp_name=183.pdf)는 공간·이동·시간·매개·상황 등 여러 경로를 살핀다. 역사적 변화에 대한 설명이 현재 학생의 추론 순서를 그대로 입증하지는 않는다.
- [Tyler와 Evans의 over 연구](https://www.cambridge.org/core/journals/language/article/abs/reconsidering-prepositional-polysemy-networks-the-case-of-over/301D069F5D7405809A673958748531CA)에서 단어가 제공하는 의미와 문맥이 더하는 정보를 나눠 보는 문제를 가져왔다. [Lindstromberg 교재 11장](https://www.benjamins.com/catalog/z.157.11byn)은 목차에서 by·near·past를 함께 다루는 구성을 확인했다.
- [Tyler·Mueller·Ho의 수업 연구](https://revistas.uvigo.es/index.php/vial/article/view/45)는 고급 학습자 14명의 to·for·at 수업을 다룬다. 한국 고등학생의 by에 같은 효과가 생긴다는 근거로 확대하지 않았다.

## 다음 검증

[수업용 비교 자료](by.html)는 저장·통신 없이 브라우저에서 열 수 있다. 10쌍은 설명용이다. 실험용 새 문항과 섞지 않는다. 처음에는 by가 보이고 해석은 가린 채, 학생이 스스로 ‘무엇이 달라지는가’를 말하게 한다. 학생이 원래 알던 뜻과 새로 짐작한 뜻을 가른다.

효과를 비교하려면 같은 예문과 해설을 쓰는 두 조건에서 의미꼴만 바꾼다. 학생별 사전 이해를 확인하고, 각 조건에 난도가 비슷한 학생이 섞이게 한다. 처음 보는 다른 동사와 수치로 즉시 확인한 뒤 며칠 후 다시 확인한다. 한국어 표현이 달라도 기한 포함 여부, 차이와 결과값, 주체와 수단을 맞히면 인정한다. 설명이 필요한지, 새로운 오해가 생겼는지도 기록한다. 확실한 해석이 둘인 문장은 오답률에서 제외한다.

다음 순서는 by·until·at·before·within의 시간 관계, by·to·from·for의 수치, by·with·through의 방법이다. 다른 뜻을 모두 ‘곁’에서 밀어내기보다 서로 경쟁하는 짧은 문장을 먼저 확보한다. 이는 제안이며 영신이 다음 연구 범위를 확정한 것은 아니다.
