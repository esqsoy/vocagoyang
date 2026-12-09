# 공통 기능 표

보카고양, 탄고고양(일어, 옛 이름 니혼고양), 빨라고양이 같이 쓰는 기능을 적는 표다. **보카고양이 본가**이고, 다른 언어판은 분가다. 공통 기능은 본가에서 먼저 만들거나 고친다. 분가는 그 기능 폴더를 가져가서 자기 설정만 바꾼다. 업데이트 소식은 분가 저장소에 직접 이슈로 알린다(26.11.26부터. 그 전에는 AL 장부 이슈였다).

- 결정: 26.11.06 영신. Claude가 세 가지를 냈다. ① 본가·분가 방식과 공통 기능 표, ② 공통 엔진 저장소, ③ AL 장부로 알리기다. 영신이 ①+③을 골랐다("전부 그렇게 하자"). 26.11.26 영신이 고양(코드·개발) 일을 AL과 분리해 ③은 거두고, 소식은 분가 저장소 이슈로 옮겼다. 단어장 셋이 다 굴러가고 공통 기능이 자리 잡으면 ②로 옮긴다. 원칙은 [PRINCIPLES 0](PRINCIPLES.md#0-목적).
- 분가 저장소에도 같은 이름의 SHARED.md를 두고 '가져간 버전' 칸을 채운다. 본가 버전과 다르면 업데이트가 밀린 것이다.

## 가져가는 법(분가)

1. 아래 표에서 그 기능의 '본가 버전' 커밋을 확인한다.
2. 그 커밋의 '같이 쓰는 파일'을 그대로 복사한다. '게임별 설정' 파일은 자기 값으로 둔다(처음이면 본가 것을 복사해 고친다).
3. 그 기능의 빌드와 검사를 돌린다. 자기 SHARED.md의 '가져간 버전'을 고치고, 자기 저장소의 "○○ 가져가기" 이슈에 커밋을 적어 닫는다.

같이 쓰는 파일을 분가에서 고쳐야 한다면 분가에서 고치지 말고 본가에 요청한다(esqsoy/vocagoyang에 이슈). 분가마다 따로 고치면 다음 업데이트 때 덮여 사라진다.

## 고칠 때(본가)

- 같이 쓰는 파일을 고치면 이 표의 '본가 버전'을 그 커밋으로 바꾸고, 분가 저장소(esqsoy/tangogoyang, esqsoy/palagoyang)에 "○○ 가져가기" 이슈를 연다. 무엇이 바뀌었는지, 설정 파일에 새 칸이 생겼는지 적는다.
- 같이 쓰는 파일에 게임별 값(이름, 저장 키, 대상 HTML, 언어)이 박혀 있으면 먼저 설정 파일로 빼고 나서 공유 기능으로 올린다.

## 공유 중인 기능

| 기능 | 폴더 | 같이 쓰는 파일 | 게임별 설정 | 본가 버전 | 탄고고양 | 빨라고양 |
|---|---|---|---|---|---|---|
| 기록 옮기기 | `pipeline/record-transfer/` | `merge.js` `runtime.js` `ui.html` `style.css` `build.cjs` `README.md` `test.cjs`(공통 검사). 실제 키 검사는 게임마다 따로(보카고양 `pipeline/tests/record-transfer.test.cjs`) | `config.json`(이름, 파일 표시 `app`, 저장 키 접두어, 옮기지 않을 키, 키 종류 패턴, 넣을 HTML) | `64d6d0e` (11.12 공통 검사 `test.cjs` 나눔. 화면 동작은 `69e8d5e`와 같다) | `69e8d5e` | `69e8d5e` |
| 저장 키 검사 | `pipeline/storage-guard/` | `check.cjs` `test.cjs` `registry.json`(앞머리 장부, 본가가 고침) `README.md` | `config.json`(이름 `game`, 볼 HTML `targets`) | `a6affe7` (11.13 처음) | 아직 | 아직 |
| 고칠 점 남기기 | `pipeline/fix-report/` | `runtime.js` `style.css` `build.cjs` `test.cjs`(공통 검사) `README.md`. 게임 흐름 검사는 게임마다(보카고양 `pipeline/tests/fix-report.test.cjs`) | `config.json`(게임 이름 `game`, 넣을 HTML `targets`(탄고고양 옛 꼴 `target`도 읽음), 저장 키 꼬리, 이상한 곳 종류 `kinds`) | `d880d7d` (12.09 기호를 ⚑에서 선 그림 연필로: `runtime.js` PENCIL·복사 글 머리 ✏️, `style.css`, `test.cjs`. 설정 새 칸 없음) · `0f8eab1` (12.08 탄고고양 것을 넘겨받음: 여러 대상, 친 답 `typed`, `.grow2.has-fix`) | 11.28 먼저 만듦(넘겨받기 전 꼴) | 아직 |

같은 주소(esqsoy.github.io)의 게임들은 저장 공간을 함께 쓴다. 저장 키 앞머리 장부와 규칙은 [storage-guard README](pipeline/storage-guard/README.md)에 있다. 새 게임 저장소를 만들 때 장부부터 본다.

## 아직 공유 준비가 안 된 기능

분가가 지금 가져가면 보카고양 값까지 딸려 간다. 공유할 때가 오면 위 '고칠 때'대로 설정부터 뺀다.

| 기능 | 폴더 | 박혀 있는 게임별 값 |
|---|---|---|
| 모아둔 카드·검색 | `pipeline/saved-cards/` | 대상 HTML과 교재 이름(FABLE·마더텅·EBS·시험 단어장) 목록이 build.cjs에 있다. 시험 단어장은 카드 ID가 `[word,si]`다. 검색 정규화는 영어 기준이다 |
| 돌파 축하 | `pipeline/milestones/` | 저장 키 `goyang-learned-words-v1` 등 |
| 진행 속도 예측 | `pipeline/pace/` | 저장 키 `goyang-pace-…` |
| 세트 완주 도장·FABLE 엔딩 | `pipeline/set-stamp/` | 저장 키 `goyang-fable-stamps-v1`, 엔딩 문구·드론 글자 |
| 발음·IPA 효과, 예외 음원 | `pipeline/ipa-effects/`, `pipeline/pronunciation-audio/` | 영어 발음 전용이다. 언어마다 따로 만든다 |
