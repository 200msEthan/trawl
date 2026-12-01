# Trawl (한국어)

[English](../../README.md) · [Tiếng Việt](README.vi.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Português (Brasil)](README.pt-BR.md) · **한국어**

> 이 짧은 번역은 AI의 도움을 받아 만들었습니다. 어색한 부분이 있으면 issue나 pull request를 열어 주세요. 가장 자세하고 최신인 것은 영어판입니다.

**정수 속에서 패턴을 찾기 위한 작은 언어.** 규칙을 반복해서 적용하고, 어디로 가는지 보고, 순환을 찾고, 어떤 성질을
가진 첫 번째 수를 찾습니다. 모든 수는 크기에 상관없이 정확한 정수입니다. 반복문은 막혔을 때 그것을 증명하고,
단어 하나로 상태가 반복되는지 알아내며, 탐색은 추측하고 되감을 수 있습니다. 네이티브 컴파일러(C를 거쳐)가 긴 탐색을 빠르게 만듭니다.

## 30초 만에 해 보기

```
git clone https://github.com/connabyss/trawl && cd trawl
pip install .
```

아래 내용을 `rivers.trawl`로 저장하세요. 규칙 x -> x + (x의 각 자릿수의 합)^2 를 따라갑니다.

```
: flow dup 10 digsum dup * + ;
1 15 [ swap dup . flow swap 1 - ] drop drop
```

```
$ trawl run rivers.trawl
1 2 6 42 78 303 339 564 789 1365 1590 1815 2040 2076 2301
```

`trawl fast rivers.trawl`은 먼저 기계어로 컴파일한 뒤 같은 결과를 출력합니다. 설치하기 싫다면
[playground/index.html](../../playground/index.html)을 내려받아 브라우저로 여세요(처음에는 브라우저용 Python인 Pyodide를
받아 오므로 인터넷이 필요합니다). Python 3.10 이상이 필요하고, `trawl fast`와 `trawl build`에는 gcc나 clang이 필요합니다.

## 어디서 왔나: 에르되시 문제 727

[OEIS A343507](https://oeis.org/A343507)은 [에르되시 문제 727](https://www.erdosproblems.com/727)에서 나왔습니다.
2021년 Daniel Mizrahi가 처음 9개 항을 찾았고, 표는 그 뒤로 5년 동안 멈춰 있었습니다. 2026년 11월, connabyss의 지휘 아래
Claude 에이전트(Anthropic의 AI)들이 C 탐색으로 3개 항 a(10), a(11), a(12)를 더 찾았고, 각각 별도의 코드로 다시 확인했습니다.
OEIS 편집자들이 2026년 11월 15일에 검토하고 승인했습니다. Trawl의 탐색으로도 이 항들을 재현할 수 있습니다.

**누가 만들었나.** Trawl은 Claude 에이전트들이 설계하고 작성했고, connabyss가 지휘했습니다. 기본 문법은 Forth에서 왔으며,
무엇을 빌려 왔고 무엇이 새로운지는 [docs/PRIOR_ART.md](../PRIOR_ART.md)에 분명히 적혀 있습니다.

## 더 알아보기

전체 정의는 [docs/SPEC.md](../SPEC.md), 표준 라이브러리는 [docs/STDLIB.md](../STDLIB.md), 나머지는
[영어 README](../../README.md)에 있습니다.
