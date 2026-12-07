# 시험 단어장 추가 검토

다섯 과정은 전체 정답 진행을 확인했다. 아래는 별도로 검토한 내용 표본이다. 토익·토플·GRE의 원본 위치는 `pipeline/exam/<과정>/setNN.json`이다. 마더텅의 기출 발췌는 원문 보존 원칙을 유지한다.

## 토익에서 확인한 안내 누락 6건

각 행에서 표제어 대신 세 번째 칸의 단어를 넣고 제출했다. 현행은 6건 모두 오답 1회와 따라쓰기였다. 메모리에서 안내용 낱말만 바꾸면 6건 모두 오답 0회로 목표어를 다시 묻는다. [전후 결과](repro.json)에서 확인할 수 있다. **이 결과는 판정 경로를 증명한다. 두 단어가 모든 문맥에서 동의어라는 뜻은 아니다.**

|세트·표제어|현재 해설의 표현|시험한 입력|편집 판단|
|---|---|---|---|
|3 designate|authorized|authorize|지정 구역과 허가 구역의 차이가 있다. 연기보다 지정 행위가 분명한 문장으로 바꿔도 좋다.|
|4 affiliate|associated|associate|제휴가 단순 관련보다 구체적이다. 아래의 두 표현을 대조한다.|
|8 projection|predictions|prediction|뒤에 s가 있다. 예측의 근거인 current orders를 살린다.|
|16 concession|compromises|compromise|양보와 타협의 차이를 살리려면 한쪽의 행동을 보여 준다.|
|17 safeguard|guarantees|guarantee|보호 조치와 보장은 의미가 다르다. 실제 조치를 보여 준다.|
|17 exclusion|exceptions|exception|보상 제외와 예외는 보험 문맥에서 특히 조심한다. 일반 동의어로 외우게 하지 않는다.|

- **designate**　Smoking is allowed only in designated areas. → The map marks the areas designated for parking. 지정된 용도를 보여 준다.
- **affiliate**　The clinic is affiliated with a large university hospital. 이 문장은 유지한다. 해설은 “이 문장에는 associate도 들어간다. affiliated with는 공식적인 제휴 관계를 강조해.”
- **projection**　Sales projections for next year are based on current orders. 유지한다. “현재 주문량을 바탕으로 계산한 예상치. 이 문장에는 prediction도 들어간다.”
- **concession**　Both sides made concessions to reach a deal. → The seller made one concession by agreeing to pay for delivery. 누가 무엇을 양보했는지 알 수 있다.
- **safeguard**　The contract includes safeguards against late payment. → As a safeguard against data loss, we keep a second copy. 보호 장치가 되는 행동이 보인다.
- **exclusion**　Read the list of exclusions before you buy travel insurance. → Flood damage is listed as an exclusion, so the insurer won't pay. 제외된 손해와 그 결과를 잇는다.

## 어미가 다르면 문장부터 바꾼다

표제어에 붙은 글자를 대체어에 그대로 붙여도 되는지 확인한다. 아래 철자 예시는 현재 UI가 실제로 그렇게 그린다는 뜻이 아니다. 학생이 화면의 빈칸에 그대로 넣어 보는 경우를 가정한 것이다.

|과정·세트|현행|제안|
|---|---|---|
|토익 14 forge|The two firms forged a partnership to enter the Asian market.|The two firms plan to **forge** a partnership to enter the Asian market. form도 같은 자리에 온다.|
|토플 4 hinder|Poor roads hindered the growth of trade in the region.|Poor roads can **hinder** trade between cities. impede도 원형으로 들어간다.|
|토플 14 execute|A computer executes billions of instructions every second.|A computer can **execute** billions of instructions per second. process에 s만 붙이는 문제를 피한다.|
|GRE 1 eclipse|The student soon eclipsed her teacher and became far more famous.|The student would soon **eclipse** her teacher in fame. surpass도 원형으로 온다.|
|GRE 8 fashion|Early humans fashioned sharp tools out of stone and bone.|Early humans learned to **fashion** tools from stone and bone. 재료에서 물건을 빚는 의미를 보인다.|
|GRE 9 plumb|No critic has fully plumbed the depths of this strange poem.|No critic can fully **plumb** the depths of this poem. probe와 어미 차이가 없다.|

## 토플에서 특히 손볼 문장

- **2 emit**　Stars emit light, while planets only reflect it. → **Stars emit their own light. The Moon reflects sunlight.** ‘별은 스스로 빛을 내. 달은 햇빛을 반사해.’ 행성의 복사까지 부정하는 only를 뺀다. [NASA JPL의 목성 내부 열과 적외선 설명](https://www.jpl.nasa.gov/news/press_kits/juno/science/).
- **3 support**　The desert can support only a few kinds of plants. → **Even a small pool of water can support life in the desert.** ‘작은 물웅덩이도 사막에서 생명이 살아갈 수 있게 해.’ 사막 전체의 식물 종류를 단정하지 않고 해설에 있는 support life를 익힌다.
- **5 meticulous**　Darwin kept meticulous notes on every plant and animal he collected. → **Darwin kept meticulous notes on the plants and animals he collected.** 모든 개체에 대한 기록을 확인해야 하는 every를 뺀다.
- **8 axis**　Earth spins on its axis once every 24 hours. → **Earth spins on its axis roughly once every 24 hours.** ‘지구는 약 24시간에 한 번 자전축을 중심으로 돌아.’ 항성 기준 자전과 태양일의 차이를 길게 설명할 필요 없이 근삿값임을 밝힌다. [NASA Earth Facts](https://science.nasa.gov/earth/facts/).
- **20 utility**　Water and electricity are utilities that every city must provide. → **The rent includes utilities such as water and electricity.** ‘집세에 수도와 전기 같은 공공요금이 포함돼.’ 도시별 공급 의무에 관한 단정을 덜고 실제 임대 광고에서 보는 결합을 준다.
