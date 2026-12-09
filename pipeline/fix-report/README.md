# 고칠 점 남기기 (fix-report)

정답이 보일 때 아래 단추 줄의 '연필 고칠 점'을 누르면(소리 · 연필 고칠 점 · 연습 선택. 기호는 26.12.08 영신이 ⚑에서 선 그림 연필로 바꿈, `runtime.js` PENCIL. 답하기 전에는 흐리게 꺼져 있다. 창에 정답이 보이기 때문이다) 저절로 넘어가기가 멈추고 아래 창이 뜬다. 이상한 곳 종류를 하나 고르고(메모는 선택) 남기면 이 기기에 쌓인다. 처음 화면 맨 위 '⚑ 고칠 점 N개 · 복사'를 누르면 글로 복사되고 보낸 것으로 표시된다. 그 글을 대화나 카톡에 붙이면 주 세션이 카드 id로 정확히 찾아 고친다.

- 결정: 26.11.28 탄고고양이 먼저 만듦(영신 "모든 단어 고양시리즈에 적용할만한 방법", 공통 기능 예외: 처음부터 같이 쓸 폴더 꼴, 1~2주 써 보고 본가가 넘겨받기. [PRINCIPLES 0](../../PRINCIPLES.md#0-목적)).
- **26.12.08 본가가 넘겨받음**(영신 "탄고고양참조해서 오류리포트 기능넣읍시다"). 이제 같이 쓰는 파일은 본가(이 폴더)에서만 고친다. 탄고고양은 [SHARED.md](../../SHARED.md) '본가 버전'을 가져간다.
- 넘겨받으며 바꾼 것(분가도 그대로 쓸 수 있다):
  - `build.cjs`: 대상이 여럿이다(`config.json`의 `targets`). 탄고고양의 `target` 한 칸도 그대로 읽는다.
  - `runtime.js`: `current()`가 `typed`(학생이 친 답, 정답과 다를 때만)를 주면 창에 '내가 친 답'을 보이고, 글의 사람 줄에 `[친 답: …]`, 기계 줄 다섯째 칸에 붙인다. 넷째 칸까지는 그대로라 옛 읽개도 읽는다.
  - `style.css`: `.grow2.has-fix`(단추 셋 줄)를 같이 쓰는 파일로 옮겼다.

## 보카고양 설정

- 대상: FABLE·마더텅·EBS·토익·토플·GRE 여섯 교재(`config.json`). 토플·GRE는 토익 엔진 복제라 `pipeline/exam/sync.cjs`도 같은 내용을 맞춘다.
- 종류: 뜻 · 예문·해석 · 해설 · 발음 · **내 답도 맞음** · 기타. '내 답도 맞음'은 빈칸에 맞는 영어를 쳤는데 틀렸다는 제보다([PRINCIPLES 3](../../PRINCIPLES.md#3-빈칸-중의성-맞는-영어를-치고-틀리게-하지-않는다)). 친 답이 함께 남는다.
- 저장 키: `goyang-fix-reports-v1` 하나를 여섯 교재가 같이 쓴다. 어느 교재 홈에서든 한꺼번에 복사한다(줄마다 교재 이름이 붙는다).
- 카드 id: 그 교재의 '모아둔 카드' id 그대로(`w.savedCardId`). FABLE은 [연습 기록 키, 연습, 표제어, 뜻 번호, 단위], 시험 단어장은 [표제어, 뜻 번호], 마더텅·EBS는 위치다.
- 게임 연결(같이 쓰는 파일 밖, 교재 HTML에 직접): 단추 `#fixBtn`, `openReveal` 첫머리 `fixReport.onReveal()`, `nextCard` 첫머리(창이 열려 있으면 넘어가지 않음, 아니면 `offReveal()`), `renderHome`에서 모아둔 카드 앞 줄, `submit`에서 `s.lastTyped`, 끝의 `window.FIX_REPORT_HOST`.
  - FABLE·시험 단어장: 멈춤은 `revealTimer`·발음 뒤 넘어가기 취소와 화면 탭·키 넘어가기 해제, 다시는 `armReveal`.
  - 마더텅·EBS: 멈춤 `cancelPendingAdvance()`, 다시 `scheduleNext(1500)`.

## 파일

| 파일 | 무엇 | 같이 쓰나 |
|---|---|---|
| `runtime.js` | 저장·글 만들기(`fixReportCore`, node에서도 돈다)와 화면(`fixReport`) | 같이 쓴다 |
| `style.css` | 단추·창·처음 화면 줄 | 같이 쓴다 |
| `build.cjs` | 대상 파일의 `FIX_REPORT_STYLE_START/END`, `FIX_REPORT_JS_START/END` 사이에 넣는다. `--check`는 같은지만 | 같이 쓴다 |
| `test.cjs` | 공통 검사(같은 카드·종류는 하나로, 400자 자르기, 글 꼴, 친 답, 보낸 표시, 깨진 값 버림) | 같이 쓴다 |
| `config.json` | 게임 이름, 대상 파일, 저장 키 꼬리, 이상한 곳 종류 | 게임마다 |

게임 쪽이 줄 것(`window.FIX_REPORT_HOST`): `storageKey()`·`course()`·`current()`(지금 카드 {id, front, answer, place, typed})·`pause()`·`resume()`·`card()`, 단추 자리를 쓰려면 `button()`. 정답이 열릴 때 `fixReport.onReveal()`, 다음 카드로 갈 때 `fixReport.offReveal()`, 처음 화면을 그릴 때 `fixReport.renderHome(부모, 앞에 둘 요소)`.

## 복사되는 글

```
✏️ 보카고양 고칠 점 2개 (26.12.8)
1. FABLE · 4세트 · Exercise 10 · 391~400 · stand(① 서다, 서 있다 (↔ sit)) — 예문·해석: 메모
2. 토익 · … · deficit(적자) [친 답: shortfall] — 내 답도 맞음
#고칠점 v1 [["FABLE","카드 id","예문·해석","메모"],["토익","카드 id","내 답도 맞음","","shortfall"]]
```

마지막 줄은 기계가 읽는다. 과학고양 '메모로 남기기'와 이름·분류를 맞출지는 과학고양이 저장을 시작할 때 정한다.

## 한계

- 기록 옮기기는 이 키를 '그 밖' 규칙(이 기기에 있으면 그대로)으로 다룬다. 보내기 전에 기기를 옮기면 옛 기기에 남는다.
- 복사가 막힌 브라우저는 글을 보여 주고 손으로 고르게 한다.

## 검사

`node pipeline/fix-report/build.cjs --check`, `node pipeline/fix-report/test.cjs`(공통), `node --test pipeline/tests/fix-report.test.cjs`(여섯 교재 흐름: 답 전 꺼짐, 정답 뒤 켜짐, 누르면 안 넘어감, 남기기, 친 답, 처음 화면 줄, 복사하면 보냄).
