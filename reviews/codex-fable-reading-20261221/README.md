# FABLE 45세트 · 독해의 기준과 관계

[직전 검수의 어휘 제안](../codex-fable-editorial-20261221/README.md)을 기준으로 b61e774에서 [ee3bdc2](https://github.com/esqsoy/vocagoyang/commit/ee3bdc2)까지 반영했다. 검수 브랜치 전용이다. [새 카드 9장](fable.html) · [MOTIF 1장 전후](motif.html)

| FABLE | 이전 | 검수본 |
|---|---:|---:|
| 표제어 | 6,198 | 6,203 |
| 카드 | 8,497 | 8,506 |
| 연습 | 780 | 781 |

45세트 맨 끝 Exercise 21에 모았다. 4세트 interest와 7세트 draw를 처음 배우는 학생에게 고급 독해 용법을 한꺼번에 요구하지 않는다. 이전 표제어의 뜻 개수를 갱신했다. agent는 어원 과정에만 있었으므로 일반 과정에서는 ①부터 시작한다. 저작 원본 set45.json의 afterRelocation은 기존 이동 연습 뒤에 놓기 위한 조립용 표시다.

## 예문

|표제어|정답을 채운 문장|선택 이유|
|---|---|---|
|draw ④|Are we **drawing** conclusions from just one case?|사례 하나로 일반화해도 될까? 빈칸 밖에 ing가 있어서 make를 쓰면 makeing이 된다. 기존 MOTIF 1세트 ④도 같은 원본으로 연결했다. 구 예문의 make 안내를 이 문장에 넘기지 않았다.|
|objective ②|A runner's time is an **objective** measure of performance.|목표라는 명사 뜻을 그대로 넣을 수 없다.|
|subjective|Judging a dancer's style can be **subjective**.|앞 문장과 같은 평가 상황에서 기록과 취향을 대비한다.|
|spatial|The map shows the **spatial** distribution of rainfall.|지역에 따른 차이. 같은 카드에서 spacial도 허용한다.|
|temporal|A timeline shows the **temporal** order of events.|지도와 연표를 대조한다. temporary와 혼동하지 않도록 한다.|
|sensory|Your skin sends **sensory** signals to your brain.|피부에서 뇌로 가는 방향을 보여 준다. sensitive, sensible과 구별한다.|
|overlap|Our classes **overlap** by ten minutes.|by가 겹치는 양을 나타낸다. 명사와 동사의 강세 차이도 알린다.|
|agent|The travel **agent** booked our flights for us.|계약서에 서명하는 사람은 proxy도 가능해 travel agent를 택했다. 48세트에는 작용의 주체를 남겼다.|
|interest ④|A mayor should put the public **interest** before personal gain.|common interest가 공통 관심사로 읽히는 문제를 피했다. 개인의 이득과 공익을 대조한다.|

[Cambridge의 draw a conclusion](https://dictionary.cambridge.org/us/dictionary/english/draw-a-the-conclusion) · [public interest](https://dictionary.cambridge.org/dictionary/english/public-interest?topic=helping-and-co-operating) · [spacial](https://dictionary.cambridge.org/dictionary/english/spacial) · [overlap의 품사별 발음](https://dictionary.cambridge.org/pronunciation/english/overlap) · [temporal](https://dictionary.cambridge.org/us/pronunciation/english/temporal) · [sensory](https://dictionary.cambridge.org/us/pronunciation/english/sensory) · [subjective](https://dictionary.cambridge.org/pronunciation/english/subjective)

## 삭제·통합 의견만 제시

0~45세트에서 단복수·파생형·방향어의 두 꼴, 영미 표현, 줄임말과 긴말을 대조했다. 모든 단어의 난이도와 출현 빈도를 새로 계산한 조사는 아니다. 아래 항목은 전부 **미반영**이다.

- 26세트 pant ① 명사만 빼고 ② 헐떡이다를 보존하는 안을 권한다. 지난번의 a pair of pants 연습은 15세트 pants에서 할 수 있다. 20세트 trousers도 이미 있다. 26세트는 바지를 가르치면서 pant를 입력하고 /pænt/를 듣는 점까지 불리하다. [pants의 복수 쓰임과 pant leg](https://dictionary.cambridge.org/dictionary/english/pants?topic=trousers)를 구분한다. 실제 통합 전 MOTIF 41세트의 두 갈래와 기존 저장 ID를 함께 검토한다.
- 독립 표제어를 하나 줄인다면 20세트 backwards를 21세트 backward 부사에 합친다. 47세트에도 뒤로 걷는 방향이 있다. 8세트 memory와 14세트 cap의 backwards는 문장에 유지한다. [부사 두 꼴](https://dictionary.cambridge.org/us/dictionary/english/backwards)을 살리고 형용사 a backward step과 구분한다. 두 부사형을 입력해도 받아 주는지 통합 때 확인한다.
- 11세트 towards는 23세트와 같은 방향 예문 대신 “The money will go towards new books.”로 용도를 연습할 수 있다. [towards와 toward](https://dictionary.cambridge.org/us/grammar/british-grammar/towards-or-toward)는 두 꼴 다 가능하다.
- 40세트 upwards는 41세트와 같은 방향 대신 “The repairs cost upwards of $500.”로 수량 표현을 익힐 수 있다. [upwards of](https://dictionary.cambridge.org/us/dictionary/english/upwards-of)는 그 액수 이상을 나타낸다.
- 짧은 꼴이 다른 맥락을 맡을 수 있으면 우선 살린다. 18세트 advertisement와 24세트 ad는 둘 다 새 전화기 광고여서 후자에 skip an ad를 넣을 만하다. 14세트 mathematics는 단수 취급, math는 do the math를 가르치므로 유지한다.

## 검증과 남은 범위

- [검사 코드](check.cjs)로 기존 FABLE 8,497장과 MOTIF 3,690장의 세트·연습 위치·제목·뜻 번호·저장 ID를 대조했다. 새 9장 입력·저장·다시 열기와 spacial 입력이 통과했다. [Chrome 자동 입력](play-final.cjs)으로 8,506장과 재접속 후 781연습 완료를 확인했다. [결과](final-cards.json)
- 390px에서 두 책 모두 채운 예문 3줄, 문제 4줄 이내. ordercheck의 앞당김 2개 이상 0장. exaudit의 기준 밖 9장에 새 카드는 없다. deepcheck의 기존 pence·kinda 경고는 게임에 빠진 저작 원고다. MOTIF 경고 0건. 한국어 후보 derive와 coincide는 길이가 다르고, WordNet의 prejudiced는 편견이라는 뜻을 더한다. spacial은 정답으로 검증했다.
- 복원 원장, session 12회씩 총 9,372판, motif, note-alternative, saved-cards, card-search, storage-guard, reading-pause, index-stats와 MOTIF 조립·공통 코드·IPA 생성 검사를 통과했다. Windows의 python3 호출은 설치된 Python 3인 python으로 연결했다. 독립 검토자의 블라인드 검산, 실기 음성 및 학생 검수는 남아 있다.
- FABLE 새 표제어 다섯 개는 모두 마더텅에 이미 있어 중복 제외 1,996에서 1,991로 바뀌었다. 두 책 누적 8,194는 같다. 시험 책의 ‘새 뜻만’ 분류는 바꾸지 않았다. TOEIC 4·20세트 overlap·subjective, TOEFL 2·7·11·12·17·22세트 interest·draw·sensory·overlap·subjective·spatial·temporal, GRE 2세트 objective는 겹치는 뜻을 검토할 자리다. TOEFL agent는 사회화 주체, overlap ②는 명사, GRE temporal은 세속 권력이어서 철자만 보고 숨기지 않는다.
- MOTIF draw는 뜻 번호를 지켰다. interest의 이해관계와 objective의 두 품사를 MOTIF에서 어떻게 묶을지는 별도 의미꼴 검산이 필요하다. 이번에는 두 항목의 MOTIF 구성을 변경하지 않았다.
