# 집필 규칙 — 「도해로 이해하는 정보보안기사」 3권 세트

정보보안기사 필기·실기 수험서. 1권 요약본, 2권 개념+문제집, 3권 기출문제집.
완성된 견본은 SECTION 03 대칭키 암호다. 쓰기 전에 견본의 앞부분과 한두 절을 읽어 밀도와 양식을 맞춘다.

- 2권 개념편 견본: `pilgi/vol2-concepts/s03-symmetric-concept.html`
- 2권 문제편 견본: `pilgi/vol2-concepts/s03-symmetric-problems.html`
- 1권 요약 견본: `pilgi/vol1-summary/s03-symmetric.html`

## 독자가 요구한 세 가지

1. **도해가 기본이다.** 개념은 글보다 그림이 먼저다. 구조 개요만 그리지 않는다. 본문에 이름이 나오는 기술·알고리즘·프로토콜·공격은 모두 "무엇이 들어가서 어떤 단계를 거쳐 무엇이 나오는지"를 그림으로 따라갈 수 있어야 한다. 가능하면 작은 실제 값이 흐르는 예(worked example)로 그린다. 프로토콜은 주고받는 메시지 순서도, 공격은 공격 전·후 상태, 자료구조는 필드 배치도를 그린다.
2. **왜 나타났는지 동기를 쓴다.** 기술마다 "그 전에는 무엇이 문제였나 → 이것이 무엇을 해결했나 → 무엇이 아직 남았나(다음 기술로 연결)"를 `.motive` 상자로 쓴다.
3. **문제가 많아야 한다.** 섹션당 30~40문제, 모든 문제에 선지별 해설.

분량은 줄이지 않는다. 정확성과 그림이 분량보다 우선이다.

## 파일과 공통 형식

- 2권 개념편 `pilgi/vol2-concepts/sNN-슬러그-concept.html`, 문제편 `pilgi/vol2-concepts/sNN-슬러그-problems.html`, 1권 요약 `pilgi/vol1-summary/sNN-슬러그.html`.
- 완결된 HTML5. `<html lang="ko">`, `<meta charset="utf-8">`, viewport 메타, `<link rel="stylesheet" href="../../assets/style.css">`.
- 인라인 `<style>`, style 속성, 스크립트, 외부 리소스를 쓰지 않는다.
- `assets/style.css`를 먼저 읽고 거기 있는 클래스만 쓴다. **style.css는 수정하지 않는다.** 부족한 점은 최종 보고에 적는다.
- 자기 담당 파일만 만든다. 다른 파일은 건드리지 않는다.

## 도해(SVG) 규칙

- `<figure class="fig"><svg viewBox="0 0 720 H" role="img"><title>…</title>…</svg><figcaption><b>그림 N-n</b> 설명</figcaption></figure>` (N은 섹션 번호).
- 폭 720 고정. 색은 클래스로만: 도형 `bx`(중립) `bx-plain`(평문·일반 데이터·정상) `bx-cipher`(암호문·공격·위험) `bx-key`(키·비밀값) `bx-proc`(알고리즘·처리·방어) `bx-note`(보조), 선 `ln` `ln-dash` `ln-bad`, 글자 `t-c`(가운데) `t-e`(오른쪽 끝) `t-s`(작게) `t-b`(굵게) `t-bad`, 화살촉 `ah` `ah-bad` `ah-dash`. fill·stroke 속성을 직접 쓰지 않는다.
- 화살표 marker는 각 svg의 `<defs>`에 두고 id는 문서 전체에서 유일하게.
- 글자가 상자를 넘치거나 요소가 겹치지 않게 좌표를 검산한다(한글 14px ≈ 글자당 14px, 영문·숫자 ≈ 8px).
- 추가 클래스: `t-m`(고정폭, 16진수·비트열, 공백 보존), `t-sb`(작고 붉은 글자), `t-sk`(작지만 본문색), `ln-bad-dash`(공격 경로 점선), `ln-thin`(축·보조선). 위·아래 첨자는 `<tspan baseline-shift="super">`/`"sub"`에 `class="t-s"`를 쓰거나 유니코드 첨자를 쓴다.
- 그림 번호: 개념편 "그림 N-n", 문제편 "그림 N-Pn", 요약본 "그림 n".
- 확신할 수 없는 세부 배선이나 수치는 단순화하고 캡션에 "단순화"라고 밝힌다. 예시 값은 직접 계산해 검산한다.

## 2권 개념편

머리: `<p class="book-head">2권 개념+문제집 · PART NN 이름 · SECTION NN</p>`, `<h1>`, `.lead` 한 문단, `.toc`, 이어서 h2 절들, 마지막 절은 "한눈에 정리"(`.key`).

- 기술마다 `.motive`(왜 등장했나) → 도해 → 짧은 설명과 표 순서.
- 절 끝에 `.trap`(수험생이 자주 틀리는 포인트)이나 `.tip`(암기 요령·실무).
- 본문 수식 한 줄은 `<p class="eq">`, 단계 목록은 `<ol class="steps">`.
- 비교는 표로. 넓은 표는 `<div class="tbl-wrap">`로 감싼다.
- 실기에 나오는 내용(명령어, 설정 파일, 로그, 패킷, 코드)은 `<pre><code>`로 실제 형태를 보여 주고 줄별로 해석한다.
- 그림 수의 기준: 대칭키 견본이 40개 이상이다. 섹션의 기술 수에 맞추되 15개 미만이면 부족한 것이다.

## 2권 문제편

머리는 개념편과 같고 h1은 "제목 — 문제편". h2 "필기형", h2 "실기형", 맨 끝 h2 "빠른 정답표".

- 섹션당 36문제 안팎: 필기형 4지선다 약 28, 실기형 약 8(단답형·서술형, 실무 섹션은 실무형 포함).
- 정보보안기사에서 반복 출제되어 온 유형을 따르되 **문장은 전부 새로 쓴다.** 실제 시험 문제, 시중 교재, 문제은행 사이트의 문장을 옮기지 않는다. 웹에서 기출 문제를 수집하지 않는다. 검증할 수 없는 회차 출처는 붙이지 않는다.
- 유형을 섞는다: 옳은/옳지 않은 것, ㄱㄴㄷ 조합, 빈칸, 계산, 사례 지문, 도해·로그·설정을 보고 푸는 문제(3문제 이상).
- 난이도는 하 20%, 중 50%, 상 30% 정도. `hot` 태그는 정말 자주 나오는 유형 10개 안팎에만.
- 문제 마크업:

```html
<section class="q" id="q01">
  <div class="q-head"><span class="q-no">01</span><span class="tag pilgi">필기</span><span class="tag">주제</span><span class="tag">난이도 중</span><span class="tag hot">빈출</span></div>
  <p class="q-body">문제 문장</p>
  <div class="q-box">보기 상자(필요할 때만)</div>
  <ol class="choices"><li>…</li><li>…</li><li>…</li><li>…</li></ol>
  <details class="ans"><summary>정답과 해설</summary>
    <p><span class="ans-key">정답 ③</span> 한 줄 핵심 이유</p>
    <ul><li>① …</li><li>② …</li><li>③ …</li><li>④ …</li></ul>
    <p>관련 개념: 이 문제가 묻는 원리와 왜 그렇게 설계됐는지 한두 문장.</p>
  </details>
</section>
```

- 실기형은 `tag silgi`와 `단답형`/`서술형`/`실무형` 태그, choices 대신 `<div class="write-lines"></div>` 2~4개, 해설에 모범답안과 채점 포인트(부분점수 기준).
- 4지선다 해설은 선지 4개를 모두 다룬다. 정답 번호는 ①~④에 고르게.
- **다 쓴 뒤 모든 문제를 처음부터 다시 풀어** 정답이 유일한지, 논란이 될 선지가 없는지 검산한다.

## 1권 요약본

`<body class="summary">`. 머리의 book-head는 "1권 요약본 · PART … · SECTION …". 시험 직전 10분에 훑는 용도.

- 서술 문단을 거의 쓰지 않는다. 도해, 비교표, `.cards` 카드, `.key`/`.trap`/`.tip`만으로 구성.
- 맨 앞에 섹션 전체를 한 장으로 보는 "지도" 도해. 도해 5개 이상. 숫자 암기 카드. 시험 함정 TOP 10.
- 인쇄 3~4쪽(HTML 20~30KB)으로 압축.

## 정확성

- 수치, 표준 번호, 조문, 명령어 옵션, 포트 번호는 시험의 정답이 되는 사실이다. 확신이 없으면 쓰지 않고 최종 보고에 "확인 필요"로 적는다.
- 학설·교재에 따라 분류가 갈리는 항목은 둘을 병기하고 `.trap`에 적는다.
- 법규는 조문 번호와 시행일을 확신할 수 있을 때만 적고, 불확실하면 보고한다.
- 용어: Substitution=치환, Permutation/Transposition=전치, Confusion=혼돈, Diffusion=확산. 영문 용어는 처음 나올 때 한 번 병기.

## 문체

수험서답게 평서문으로 간결하게. 시중 교재의 문장을 흉내 내지 않고 직접 쓴다.

## 끝나면

`python3 -I`로 html.parser 태그 짝 검사, svg 블록 XML 파싱 검사, 문제 수와 정답 분포 검사를 한다. `rsvg-convert`가 있으니 그림 몇 개를 렌더링해 눈으로 확인한다(svg에 xmlns와 style.css의 svg 규칙을 넣은 임시 사본을 scratchpad에 만들어서). 임시 파일은 프로젝트 폴더에 남기지 않는다. scratchpad는 여러 작가가 함께 쓰므로 반드시 자기 파일 이름으로 된 하위 폴더(예: `scratchpad/s04-concept/`)를 만들어 그 안에서만 작업하고, 다른 폴더의 파일은 건드리지 않는다.

최종 보고는 짧게: 파일 경로, 그림 수, 문제 수와 정답 분포, 단순화한 그림, 확인이 필요한 사실, style.css에 부족했던 점.
