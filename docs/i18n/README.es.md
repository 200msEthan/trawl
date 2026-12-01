# Trawl (Español)

[English](../../README.md) · [Tiếng Việt](README.vi.md) · **Español** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

> Esta traducción corta se hizo con ayuda de IA. Si algo no suena bien, abre un issue o un pull request. La versión en inglés es la completa y la más reciente.

**Un lenguaje pequeño para buscar patrones en los números enteros.** Repite una regla, mira adónde va, encuentra los
ciclos, busca el primer número con una propiedad. Cada número es un entero exacto de cualquier tamaño. Los bucles
prueban cuándo están atascados, una sola palabra detecta cuándo el estado se repite, y las búsquedas pueden adivinar
y retroceder. Un compilador nativo (a través de C) hace rápidas las búsquedas largas.

## Pruébalo en 30 segundos

```
git clone https://github.com/connabyss/trawl && cd trawl
pip install .
```

Guarda esto como `rivers.trawl`. Sigue la regla x -> x + (suma de los dígitos de x)^2:

```
: flow dup 10 digsum dup * + ;
1 15 [ swap dup . flow swap 1 - ] drop drop
```

```
$ trawl run rivers.trawl
1 2 6 42 78 303 339 564 789 1365 1590 1815 2040 2076 2301
```

`trawl fast rivers.trawl` imprime lo mismo, pero antes lo compila a código máquina. ¿Sin instalar? Descarga
[playground/index.html](../../playground/index.html) y ábrelo en el navegador (la primera vez descarga Python para el
navegador, Pyodide, así que necesita internet). Necesitas Python 3.10 o más nuevo, y gcc o clang para `trawl fast` y `trawl build`.

## De dónde salió: el problema 727 de Erdős

[OEIS A343507](https://oeis.org/A343507) viene del [problema 727 de Erdős](https://www.erdosproblems.com/727).
Daniel Mizrahi encontró los primeros nueve términos en 2021, y la tabla se quedó ahí cinco años. En noviembre de 2026,
unos agentes Claude (la IA de Anthropic), dirigidos por connabyss, encontraron tres términos más, a(10), a(11) y a(12),
con búsquedas en C, y cada uno se comprobó otra vez con código aparte. Los editores de la OEIS los revisaron y aprobaron
el 15 de noviembre de 2026. La búsqueda de Trawl también los reproduce.

**Quién lo hizo.** Trawl lo diseñaron y escribieron agentes Claude, dirigidos por connabyss. La sintaxis base viene de
Forth, y [docs/PRIOR_ART.md](../PRIOR_ART.md) dice claramente qué es prestado y qué es nuevo.

## Más información

La definición completa está en [docs/SPEC.md](../SPEC.md), la biblioteca en [docs/STDLIB.md](../STDLIB.md), y todo lo
demás en el [README en inglés](../../README.md).
