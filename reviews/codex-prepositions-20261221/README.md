# 전치사 24개를 처음 보는 문장에 대 보기

2026-12-21 · 검수 브랜치 codex/prepositions-20261221 · 기준 3c018a0 · [대조안 고정 2f21631](https://github.com/esqsoy/vocagoyang/commit/2f21631) · [MOTIF 9장 변경 bd68d85](https://github.com/esqsoy/vocagoyang/commit/bd68d85) · 공개 전

[수업용 36쌍](pairs.html) · [기본 26쌍과 반례](GUIDE.md) · [수록 카드](cards.tsv) · [동사 결합](groups.tsv) · [다른 책 문장별 판정](sample.tsv) · [FABLE 편집 회의](FABLE.md)

> You can sign up **until** noon.<br>
> You must sign up **by** noon.

둘 다 정오가 마감처럼 들린다. 계속되는 건 무엇일까? 첫째에서는 등록할 수 있는 상태다. 둘째에서는 늦어도 정오까지 한 번 등록을 마쳐야 한다. ‘등록은 한 번 하는 일이니까 until은 틀린다’고 배운 학생은 첫 문장을 놓친다. **동사 하나를 넘어 can과 not이 어디까지 걸리는지 읽도록 하자.** [Cambridge의 until](https://dictionary.cambridge.org/grammar/british-grammar/until)과 [by](https://dictionary.cambridge.org/grammar/british-grammar/by-time)를 대조했다.

## 1. 어디까지 고쳤나

FABLE 5세트의 by 세 장과 14세트의 한 장이 MOTIF 20세트에 모인다. [by 시범](../codex-motif-by-20261221/README.md)의 지적을 검수본에 옮겼다. 실제로 확인한 문제와 **수업에서 시험할 표현**을 분리해 적었다.

|표제어|수록 문장에 맞지 않는 추론|검수본에서 시험할 문구|
|---|---|---|
|by 4장|‘곁에 있는 것의 힘으로’에서 금요일의 곁을 강조하면 토요일을 배제할 근거가 없다. 기존 해설은 기한을 정확히 설명했다.|Ⅰ 바로 곁에 자리를 잡다 / Ⅱ 일이 어떻게 이뤄졌나 / Ⅲ 늦어도 그때까지. Ⅱ에서는 학교에 갈 때 이용한 지하철과 창문을 깬 바람을 각 연결 줄에서 짚는다.|
|for 3장|‘두 시간 몫을 다 채워서’는 시간을 미리 배정받거나 채워야 한다는 인상을 준다. I studied for two hours.에는 그런 조건이 없다.|Ⅰ 어디를 향하는지 짚다 / Ⅱ 시작부터 끝까지 길이를 재다. Ⅰ은 선물을 받을 사람과 감사가 향한 일을 잇는다.|
|with 2장|같이 영화를 보는 데 이동은 필요 없다. 열쇠가 옆에 있기만 하면 문을 열 수 있는 것도 아니다.|‘그 자리에 함께 있다’로 바꾸고 도구에는 문을 여는 손에 열쇠가 들려 있는 장면을 붙였다.|

원본은 [fable05.json](../../pipeline/motif/all/fable05.json)이다. 학생에게 어느 한 줄이 더 잘 통하는지는 미검증이다. 특히 by Ⅱ는 주체와 방법을 가르는 데 연결 줄이 필요하고 for Ⅰ은 이유를 목적과 혼동할 여지가 있다. with는 혼자 읽으면 단순한 동석이다. 다음 검수에서 연결 줄을 가려 보고, 틀린 뜻을 새로 만들어 내는지 먼저 본다. FABLE과 공유하는 뜻·예문·해설, 표제어, 순서, 판정, 화면 코드는 건드리지 않았다.

## 2. 무엇을 보고 판정했나

- [카드 144장](cards.tsv)은 표제어가 정확히 일치하는 FABLE 91장과 MOTIF 48장, 시간 대조어 during·till의 3장과 2장이다. 중복 학습을 포함한다. 단어의 표기부터 잡았기 때문에 형용사·접속사·부사도 있다. 위치는 책/세트/연습/저장 순번이다. 빈 필드는 —로 표시했다.
- [결합 100장](groups.tsv)은 지정한 24개 중 하나가 독립 토큰으로 들어 있는 복합 표제어다. FABLE 50세트 54장과 MOTIF 전 세트 46장, 표기 65가지다. 같은 표기에는 두 뜻을 함께 비교할 수 있게 공통 판정을 붙였다. 일반 예문에 우연히 들어 있는 모든 전치사나 off·out만 있는 구동사까지 조사한 수는 아니다.
- [기본안](GUIDE.md)을 먼저 고정했다. TOEIC·TOEFL·GRE에서 by가 있는 문장과 두 책의 중복을 뺀 뒤 표기당 최대 세 개를 결정적으로 추출했다. [73문장](sample.tsv)은 TOEIC 25, TOEFL 27, GRE 21이다. 첫 출현을 편집자가 읽고 직접 41, 보완 25, 별도 6, 유보 1로 분류했다. 첫 단서나 대조로 관계가 드러나면 직접, 비유 확장·다른 갈래·문형이 더 필요하면 보완이다. **학습자 정답률도 무작위 빈도 통계도 아니다.**
- by는 [선행 검토 239문장 242건](../codex-motif-by-20261221/evidence.tsv)을 그대로 참조한다. 앞선 분류 기준이 달라 합산하지 않았다. 이번 표본에서 till 한 건은 [땅을 가는 동사](https://dictionary.cambridge.org/dictionary/english/till)였다. to 세 문장의 첫 to는 모두 부정사였다. since는 법이 폐지된 때부터인지, 폐지됐기 때문인지 양쪽이 가능한 문장이 하나 남았다. 이 셋을 시간·방향 독해의 성공 사례로 세지 않았다.
- 아래 보충 예시는 **결과를 본 뒤** 빈 용법을 찾아 읽었다. 판정 표본에 추가하지 않았다. 수업용 36쌍도 연습 자료다. 고정한 첫 by 쌍의 be here는 각 시점에 실제로 자리에 있을 것이라는 기대까지 생겨서, [수업판](pairs.html)에서는 첫 문장을 I’ll get here by six.로 좁혔다. 파일을 내려받아 브라우저에서 열면 한 쌍씩 해석을 가리고 넘길 수 있다. 통신·저장 기능은 없다.

## 3. 학생이 잘못 짐작할 지점

### 시간의 선에서 점과 길이를 나눈다

|질문|같은 장면에서 바꾸어 읽기|놓치기 쉬운 점|
|---|---|---|
|정각 도착은?|before six / by six / at six / after six|before에는 늦고, by에는 허용되고, at에는 딱 맞고, after에는 너무 이르다. around six는 여유 폭을 정해 주지 않는다.|
|여섯 시 전에는?|I waited until six. / I didn’t leave until six.|기다림과 떠나지 않음이 각각 이어진다. 부정문을 보고 until 자체의 뜻을 ‘이후’로 뒤집지 않는다. till도 같은 끝점을 잡는다.|
|언제부터, 얼마나?|The manager position has been vacant since March. / for three months|TOEIC 1-2 vacant에서 March는 빈자리로 남기 시작한 때다. 지금이 몇 월인지 없이 기간을 계산할 수 없다. from March to May는 양 끝을 정한다.|
|언제 일어났나?|during class / throughout class / for an hour|수업 중, 수업 내내, 한 시간 동안. during도 전체와 양립한다. [during과 for](https://dictionary.cambridge.org/grammar/british-grammar/during-or-for)|
|10분 후와 제한 시간은?|Start in ten minutes. / Finish within ten minutes. / I finished in ten minutes.|시작까지 기다릴 시간, 허용된 최대 길이, 실제 걸린 시간. 동사와 시제를 바꿔서 읽는다. [within](https://dictionary.cambridge.org/grammar/british-grammar/within)|
|때가 같은데 왜 다를까?|at night / on Monday night / in March|시각·하루·큰 기간은 첫 길잡이다. at night와 특정 요일 밤은 관습까지 배운다. on time은 예정에 맞게, in time은 늦기 전에다. [시간 표현](https://dictionary.cambridge.org/grammar/british-grammar/time) · [at/on/in](https://dictionary.cambridge.org/grammar/british-grammar/at-on-and-in-time)|

날짜 단위의 until Friday는 금요일의 어느 시각까지인지 고정하지 않는다. 경계 포함을 처음 보여 줄 때는 날짜 대신 시각을 쓴다. by와 until을 같은 빈칸에 넣고 문맥을 지우면 둘 다 가능한 문제가 생긴다. 영어로 성립하는 문장을 먼저 두고 결과가 어떻게 다른지 묻는다.

### 수치에서 ‘무슨 수인가’를 먼저 묻는다

> The price rose **from $60 to $75**.<br>
> It rose **by $15**, or **by 25%**.<br>
> It stayed **at $75** for a week.

60은 시작, 75는 도착, 15는 두 눈금의 차이다. 25%는 차이를 시작값으로 나눈 값이다. an increase **of** 25% **in** price에서는 오른 폭과 오른 항목을 나눈다. over $75는 75 초과, under $75는 75 미만이다. over the past year는 기간이다. by the hour는 계산 단위여서 몇 시간 일했는지 모른다. four to one은 비율이다. [increase](https://dictionary.cambridge.org/dictionary/english/increase) · [over](https://dictionary.cambridge.org/grammar/british-grammar/over) · FABLE 49세트 2~3연습

### 공간에서 무엇을 기준으로 보나

- **at / in / on**　버스 정류장을 약속 지점으로 볼 때, 가방을 내부로 볼 때, 종이를 글이 실리는 면으로 볼 때. 전치사를 한국어 ‘에’만으로 암기하면 모두 같아진다. [장소의 at/on/in](https://dictionary.cambridge.org/grammar/british-grammar/at-on-and-in-place)
- **in / into, on / onto**　동작이 있으면 무조건 긴 쪽을 쓴다고 가르치면 안 된다. put in, jump on도 이동이 가능하다. [in과 into](https://dictionary.cambridge.org/grammar/british-grammar/in-into) · [on과 onto](https://dictionary.cambridge.org/grammar/british-grammar/on-onto) · [hold onto](https://dictionary.cambridge.org/dictionary/english/hold-onto)
- **along / across / through / around**　길을 기준으로 길이 방향과 폭 방향, 터널 내부, 호수를 중심으로 한 둘레를 가른다. around the world와 across Australia는 여러 지역에 걸친 분포다. through the body는 신호가 몸 밖으로 나간다는 뜻까지 보장하지 않는다. [경로 대조](https://dictionary.cambridge.org/grammar/british-grammar/across) · [along](https://dictionary.cambridge.org/grammar/british-grammar/along)
- **between / among**　FABLE 5-9가 이미 ‘셋 이상에도 쓴다’를 잘 살렸다. 개별 상대가 분명한 셋과 무리 속 한 명을 비교한다. 배분에서는 서로 관점이 겹치므로 자동 판정 규칙으로 쓰지 않는다. [Cambridge](https://dictionary.cambridge.org/grammar/british-grammar/between-or-among) · [셋 이상의 사례](https://www.grammarly.com/blog/commonly-confused-words/between-among/)

### 방법과 원인을 갈라 읽는다

> The door was opened **by Jo** **with a key**.<br>
> Jo opened it **by turning the key**.<br>
> Jo found the key **through a friend**.

주체, 손에 든 도구, 취한 동작, 연결해 준 경로다. 바람도 창문을 깰 수 있고 친구도 매개가 될 수 있으니 ‘사람이면 by, 사물이면 with’는 버린다. [with](https://dictionary.cambridge.org/grammar/british-grammar/with) · [by](https://dictionary.cambridge.org/grammar/british-grammar/by)

보충 대조로 TOEIC 1-1 relocate **to a larger building**은 이동 목적지, TOEFL 1-1 leads **to a loss**는 결과다. GRE 2-1 used **to the adulation**은 익숙한 대상이다. 세 문장을 I want **to see**와 비교한다. look forward **to seeing**에서는 전치사 뒤에 동명사가 온다. [to](https://dictionary.cambridge.org/grammar/british-grammar/to) · [look forward to](https://dictionary.cambridge.org/grammar/british-grammar/word-patterns-look-forward-to)

TOEIC 1-3 hired her **for her expertise**와 GRE 1-1 commended the witness **for her courage**에서 for 뒤는 이유다. TOEFL 6-2 pasture **for their cattle**에서는 목초지를 사용할 소가 온다. for가 항상 목적이라면 앞 두 문장을 놓친다. **substitute A for B**와 **replace B with A**에서는 둘 다 A를 쓴다. [Oxford의 substitute](https://www.oxfordlearnersdictionaries.com/us/definition/english/substitute_2)는 다른 틀도 제시하므로 동사만 외워 앞뒤를 정하지 않는다.

## 4. 결합 100장에서 배울 것

[동사 결합표](groups.tsv)의 분류는 수업에서 어디까지 힌트를 줄지에 대한 편집 판단이다. 전치사, 부사 역할의 불변화사, 여러 낱말로 굳은 표현을 같은 문법 범주로 간주하지 않는다. [Cambridge의 다어동사 구분](https://dictionary.cambridge.org/grammar/british-grammar/prepositional-verbs)을 참고했다.

|판정|카드|어디까지 짐작시키나|
|---|---:|---|
|직결|17|come in, break through는 공간 그림이 바로 도움이 된다. result from은 출처를 원인으로 읽는다.|
|보완|50|turn over는 뒤집기와 통제권 넘기기를 연결한다. take on의 책임과 새 성질은 뒤 명사를 읽어야 한다.|
|묶음|33|count on의 신뢰, give in의 굴복, put up with의 인내는 표현 전체로 배운다. ‘그림을 보면 뜻을 안다’고 약속하면 안 된다.|

여기서 직결은 **해당 책에서 배운 갈래**까지 허용한다. 앞선 73문장 판정과 잣대가 다르다. 한 표제어 안에서 여러 뜻이 갈리면 둘을 모두 가르치는 데 필요한 수준으로 잡았다. [result from](https://dictionary.cambridge.org/us/dictionary/english/result-from)과 [result](https://dictionary.cambridge.org/dictionary/english/result)를 대조한 수업안은 [편집 회의](FABLE.md)에 뒀다.

## 5. 연구 근거와 다음 확인

- [Rhee의 by 연구](https://srhee.net/NFUpload/nfupload_down.php?name=183.pdf&tmp_name=183.pdf)와 [Tyler·Evans의 over 연구](https://www.cambridge.org/core/journals/language/article/abs/reconsidering-prepositional-polysemy-networks-the-case-of-over/301D069F5D7405809A673958748531CA)를 읽는 기준은 같다. 의미 사이에 경로가 존재해도 학생이 그 순서로 추론할지는 별개다. 공의 곡선과 벽을 넘는 관계처럼 장면과 단어가 맡은 정보를 나눈다.
- [Tyler·Mueller·Ho의 to·for·at 수업](https://revistas.uvigo.es/index.php/vial/article/view/45)은 고급 학습자 14명 대상이다. [Kilimci의 수직 전치사 연구](https://jlls.org/index.php/jlls/article/view/745/0)는 용례를 함께 보는 수업에서 사전·사후·지연 검사를 썼다. 이 앱의 한국 고등학생에게 같은 결과가 나온다고 추정하지 않는다.
- 실제 수업에서는 36쌍을 가르친 뒤 처음 보는 문항을 따로 쓴다. 같은 예문·해설에 옛 의미꼴과 새 의미꼴만 달리하고, 학생별 사전 이해를 기록한다. 즉시와 며칠 뒤에 **정각 가능 여부, 이어지는 상태, 차이와 결과, 원인과 방법**을 말하게 한다. 어느 쪽으로도 읽히는 경우는 채점에서 빼고, 새 오해가 늘었으면 해당 줄을 되돌린다.

## 재현

전체 Git 이력이 있는 사본에서 이 폴더로 이동한다. [audit.py](audit.py)는 기준본에서 추출하고 [verify.py](verify.py)는 세 표의 원문·위치 및 변경된 9장의 필드 범위를 대조한다. 사람의 판정과 학습 효과는 검사하지 않는다.

```sh
python -B -X utf8 audit.py
python -B -X utf8 audit.py --inventory
python -B -X utf8 verify.py
node play-motif.cjs
```

[자동 플레이](play-motif.cjs)는 Playwright와 Chrome을 사용한다. 다른 설치 경로는 PW_CHROMIUM으로 지정한다. [결과](motif.json)는 3,690장, 522연습, 다시 불러온 뒤 522연습 완료다. added 122는 이전 구동사 증보분이다. 이번에 추가한 카드는 없다. 생성물 대조, deepcheck, 표시 테스트, 390px 줄 수, 시험 엔진·IPA·통계 검사를 통과했다. 수업판은 Chrome 320·390·900px에서 36쌍의 열기·넘기기·목록 이동을 확인했다. 실제 iPhone과 학생 학습은 확인하지 않았다.
