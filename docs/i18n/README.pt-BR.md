# Trawl (Português do Brasil)

[English](../../README.md) · [Tiếng Việt](README.vi.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **Português (Brasil)** · [한국어](README.ko.md)

> Esta tradução curta foi feita com ajuda de IA. Se algo soar estranho, abra uma issue ou um pull request. A versão em inglês é a completa e a mais recente.

**Uma linguagem pequena para procurar padrões nos números inteiros.** Repita uma regra, veja para onde ela vai, ache os
ciclos, procure o primeiro número com uma propriedade. Todo número é um inteiro exato de qualquer tamanho. Os laços
provam quando estão travados, uma única palavra detecta quando o estado se repete, e as buscas podem chutar e voltar
atrás. Um compilador nativo (via C) deixa as buscas longas rápidas.

## Experimente em 30 segundos

```
git clone https://github.com/connabyss/trawl && cd trawl
pip install .
```

Salve isto como `rivers.trawl`. Segue a regra x -> x + (soma dos dígitos de x)^2:

```
: flow dup 10 digsum dup * + ;
1 15 [ swap dup . flow swap 1 - ] drop drop
```

```
$ trawl run rivers.trawl
1 2 6 42 78 303 339 564 789 1365 1590 1815 2040 2076 2301
```

`trawl fast rivers.trawl` imprime a mesma coisa, mas antes compila para código de máquina. Sem instalar? Baixe
[playground/index.html](../../playground/index.html) e abra no navegador (na primeira vez ele baixa o Python para
navegador, Pyodide, então precisa de internet). Você precisa do Python 3.10 ou mais novo, e de gcc ou clang para `trawl fast` e `trawl build`.

## De onde veio: o problema 727 de Erdős

[OEIS A343507](https://oeis.org/A343507) vem do [problema 727 de Erdős](https://www.erdosproblems.com/727).
Daniel Mizrahi achou os nove primeiros termos em 2021, e a tabela parou ali por cinco anos. Em novembro de 2026,
agentes Claude (a IA da Anthropic), dirigidos por connabyss, acharam mais três termos, a(10), a(11) e a(12), com
buscas em C, e cada um foi conferido de novo com código separado. Os editores da OEIS revisaram e aprovaram em
15 de novembro de 2026. A busca do Trawl também reproduz esses termos.

**Quem fez.** O Trawl foi projetado e escrito por agentes Claude, dirigidos por connabyss. A sintaxe básica vem do
Forth, e [docs/PRIOR_ART.md](../PRIOR_ART.md) diz claramente o que é emprestado e o que é novo.

## Saiba mais

A definição completa está em [docs/SPEC.md](../SPEC.md), a biblioteca em [docs/STDLIB.md](../STDLIB.md), e todo o resto
no [README em inglês](../../README.md).
