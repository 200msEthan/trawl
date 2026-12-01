# Trawl（简体中文）

[English](../../README.md) · [Tiếng Việt](README.vi.md) · [Español](README.es.md) · **简体中文** · [日本語](README.ja.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

> 这份简短的翻译借助 AI 完成。如果有不准确的地方，欢迎提 issue 或 pull request。英文版是最完整、最新的版本。

**一门用来在整数里寻找规律的小语言。** 反复套用一条规则，看它走向哪里，找出循环，搜索第一个具有某种性质的数。
每个数都是任意大小的精确整数。循环卡住时会给出证明，一个词就能发现状态重复，搜索可以猜测并回退。
原生编译器（经由 C）让长时间的搜索跑得很快。

## 30 秒试试

```
git clone https://github.com/connabyss/trawl && cd trawl
pip install .
```

把下面的内容存为 `rivers.trawl`。它按规则 x -> x + (x 的各位数字之和)^2 前进：

```
: flow dup 10 digsum dup * + ;
1 15 [ swap dup . flow swap 1 - ] drop drop
```

```
$ trawl run rivers.trawl
1 2 6 42 78 303 339 564 789 1365 1590 1815 2040 2076 2301
```

`trawl fast rivers.trawl` 会打印同样的结果，只是先编译成机器码。不想安装？下载
[playground/index.html](../../playground/index.html) 用浏览器打开即可（第一次需要联网下载浏览器版 Python，Pyodide）。
需要 Python 3.10 或更高版本；`trawl fast` 和 `trawl build` 还需要 gcc 或 clang。

## 它从哪里来：Erdős 问题 727

[OEIS A343507](https://oeis.org/A343507) 来自 [Erdős 问题 727](https://www.erdosproblems.com/727)。
2021 年 Daniel Mizrahi 找到了前九项，此后表格停了五年。2026 年 11 月，几个 Claude 智能体（Anthropic 的 AI）
在 connabyss 的指挥下用 C 搜索找到了另外三项 a(10)、a(11)、a(12)，每一项都用独立代码重新核对过。
OEIS 编辑在 2026 年 11 月 15 日审核并批准了它们。Trawl 本身的搜索也能重现这三项。

**谁做的。** Trawl 由 Claude 智能体设计和编写，connabyss 负责指挥。核心语法来自 Forth，
[docs/PRIOR_ART.md](../PRIOR_ART.md) 写清了哪些是借来的、哪些是新的。

## 了解更多

完整定义见 [docs/SPEC.md](../SPEC.md)，标准库见 [docs/STDLIB.md](../STDLIB.md)，其余内容见
[英文 README](../../README.md)。
