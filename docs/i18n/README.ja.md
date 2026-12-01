# Trawl（日本語）

[English](../../README.md) · [Tiếng Việt](README.vi.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · **日本語** · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

> この短い翻訳は AI の助けを借りて作りました。おかしなところがあれば、issue か pull request で教えてください。いちばん詳しく新しいのは英語版です。

**整数の中にパターンを探すための小さな言語。** ルールを繰り返し当てはめ、どこへ向かうかを見て、ループを見つけ、
ある性質を持つ最初の数を探します。数はすべて、どんな大きさでも正確な整数です。ループは行き詰まったことを証明でき、
一つの単語で状態の繰り返しを見つけ、探索は推測して巻き戻せます。ネイティブコンパイラー（C 経由）で長い探索も速く動きます。

## 30 秒で試す

```
git clone https://github.com/connabyss/trawl && cd trawl
pip install .
```

次の内容を `rivers.trawl` として保存します。ルール x -> x + (x の各桁の和)^2 をたどります。

```
: flow dup 10 digsum dup * + ;
1 15 [ swap dup . flow swap 1 - ] drop drop
```

```
$ trawl run rivers.trawl
1 2 6 42 78 303 339 564 789 1365 1590 1815 2040 2076 2301
```

`trawl fast rivers.trawl` は先に機械語へコンパイルしてから、同じものを出力します。インストールしたくなければ、
[playground/index.html](../../playground/index.html) をダウンロードしてブラウザーで開いてください（初回はブラウザー用の
Python、Pyodide を取得するのでインターネットが必要です）。Python 3.10 以上と、`trawl fast` と `trawl build` には gcc か clang が必要です。

## 生まれたきっかけ：エルデシュ問題 727

[OEIS A343507](https://oeis.org/A343507) は [エルデシュ問題 727](https://www.erdosproblems.com/727) から来ています。
2021 年に Daniel Mizrahi が最初の 9 項を見つけ、表はそこで 5 年間止まっていました。2026 年 11 月、connabyss の指示で
Claude エージェント（Anthropic の AI）が C の探索でさらに 3 項 a(10)、a(11)、a(12) を見つけ、それぞれ別のコードで確認しました。
OEIS の編集者が 2026 年 11 月 15 日に審査して承認しています。Trawl の探索でもこの 3 項を再現できます。

**作ったのは。** Trawl は Claude エージェントが設計して書き、connabyss が指揮しました。基本の文法は Forth から来ており、
何を借りて何が新しいかは [docs/PRIOR_ART.md](../PRIOR_ART.md) にはっきり書いてあります。

## もっと知る

完全な定義は [docs/SPEC.md](../SPEC.md)、標準ライブラリは [docs/STDLIB.md](../STDLIB.md)、そのほかは
[英語の README](../../README.md) にあります。
