# 낙원농장 작업일지 (duck-worklog)

- 앱 본체: `index.html` 한 파일. 고칠 때마다 `VER='vNN'` 숫자를 올린다.
- 답변은 한국어로. 앱이 무거워지거나 Firebase 읽기가 늘어날 수 있는 수정이면 미리 알리고 더 가벼운 방법을 제시한다.

## 사용설명서 (_manual/)
- `_manual/index.html` + `_manual/img/` 가 사용설명서 원본이다. 인터넷 주소로 공개하지 않는다(사용자 요청):
  폴더 이름이 `_`로 시작해서 GitHub Pages(Jekyll)가 올리지 않는다. `.nojekyll` 파일을 만들면 공개되니 만들지 말 것.
  앱 안에도 설명서 링크를 넣지 않는다.
- **앱을 고치면 같은 커밋에서 설명서도 고친다**: 바뀐 화면의 설명 글, 그림(스크린샷), 표지·맨 아래의 버전(vNN)과 날짜.
- 설명서를 고친 뒤 사용자 컴퓨터에 받아 둘 파일도 새로 만든다:
  `낙원농장 작업일지 사용설명서.pdf` 와 그림이 들어간 한 파일짜리 `.html` (내려받기 폴더에 저장).

## 설명서 그림 다시 찍기 (_tools/manual/)
가짜 Firebase(`mock.js`)와 예시 자료(`seed.py`)로 앱을 띄워 Playwright로 찍는다. 실제 농장 자료는 쓰지 않는다.
```
cd _tools/manual
python3 seed.py          # seed.json 생성
python3 shots.py         # 기본 화면들 → /home/claude/shots/*.png
python3 shots2.py        # 분동·통계·정산·직원 화면 등
```
찍은 png는 잘라서 `_manual/img/*.webp`(품질 80)로 저장한다. `man.py`는 설명서 화면 확인과 PDF 만들기.
