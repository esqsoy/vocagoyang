# MOTIF 역방향 쓰기 (톨킨, 블라인드)

MOTIF = 뜻이 여럿인 영어 단어마다 의미 영역 전체를 담는 한국어 정의 문장 하나(보카고양 FABLE 안의 단어장, 한국 중고생용). 예: cast = "던져서 범위 안에 들게 하다"(그물·그림자·마법은 던져서 덮고, 쇳물·배우·표는 던져서 틀·배역·함에 넣는다).

다른 팀원(이솝)이 따로 쓰고 있다. 너는 **그 초안을 보지 않고**(drafts 폴더의 pilot20-aesop 파일과 scratchpad의 out-aesop 파일을 열지 마라) 뜻 목록만 보고 독립적으로 쓴다. 나중에 두 판본이 공유하는 성분을 견준다.

읽을 것: `/home/user/vocagoyang/PRINCIPLES.md` 16절(설계 원칙), `/home/user/vocagoyang/reports/MOTIF 핵심 의미 연구 자료.md` 7·8절(쓰는 기준: 구체 장면, 성분 두세 개, 20자 안팎, "A 또는 B" 나열 금지 → 갈래 Ⅰ Ⅱ, 이웃 단어와 구별, 학습자 기준의 갈래·예외).
입력: `/home/user/vocagoyang/pipeline/motif/drafts/pilot20-fable-senses.json`(20단어의 FABLE 뜻 카드: ko·예문). cast는 이미 정해졌으니 빼고 19단어. FABLE 뜻 외에 네가 아는 **지금 영어의 흔한 뜻**도 함께 고려하라.

단어마다 쓸 것: `motifs`(문장, 갈래면 둘 이상), FABLE 뜻 번호마다 `tier`(1 성분이 그대로 켜짐 / 2 한 뜻을 거쳐 닿음 / out 예외)와 켜진 성분 한 마디, 흔한 책 밖 뜻 2~3개와 그 tier, `why`(문장을 이렇게 쓴 이유 한 줄).
결과: `/tmp/claude-0/s/887423387561/scratchpad/motif/out-tolkien-a4.json` 하나(`[{word, motifs, senses:{"1":{tier,lit}}, beyond:[[use,tier]], why}]`). 마지막 답은 짧게: 갈래로 나눈 단어, 예외로 본 뜻, 가장 자신 없는 단어 셋. 저장소는 읽기만 한다.
