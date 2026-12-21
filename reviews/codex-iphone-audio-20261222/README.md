# iPhone 소리 중단 제보 · 2026-12-22

공개 FABLE·MOTIF의 HTML을 받아 main 380b2ce와 일치하는지 확인했다. 일곱 과정 모두 공개본과 직전 검수본 30348df의 발음·효과음 재생 경로는 같았다. 제보 기기에서 무슨 소리가 어느 시점에 끊겼는지는 확인 전이다.

## 확인한 결함과 조치

- [iOS Safari에서 탭 전환·화면 잠금으로 중단될 수 있는 Web Audio](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/state)를 복구하는 처리가 없었다. b3303c8에서는 연습 진입·터치·키 입력·가상 키보드 입력 때 효과음 장치를 준비한다. suspended와 interrupted는 재개하고 closed는 다시 만든다. 재개 거부는 학습을 막지 않는다.
- [브라우저 음성 합성이 일시정지된 경우](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/resume) 기존 발화를 취소하고 다음 단어를 읽기 직전에만 재개를 요청한다. 화면 복귀만으로 이전 발음을 다시 틀지 않는다. 예외 음원과 무음 설정, 발음 선택, 학습 기록은 그대로다.

## 확인 범위

[모의 검사](../../pipeline/ipa-effects/tests/audio-resume.test.cjs)에서 기존 코드의 첫 조작 검사가 실패하고 변경 후 일곱 과정이 통과했다. 숨은 탭, 무음, 재개 거부, 가상 키보드, 합성 일시정지를 포함했다. Windows Chrome에서 일곱 과정의 실제 AudioContext를 suspend한 뒤 터치와 키 입력으로 running 상태가 되는 것과 무음 유지도 확인했다.

실제 iPhone에서 들리는지는 미확인이다. 기기 무음과 게임 무음, 미디어 음량, 출력 기기를 확인한 뒤 새 탭 첫 문제와 화면 잠금 후 복귀를 비교한다. 효과음, 일반 단어 자동 발음, 정답 터치 재생, 별도 음원(예: contract)을 구분한다. 기기 설정이나 운영체제의 재생 제한은 우회하지 않는다.
