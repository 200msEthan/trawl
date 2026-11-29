# Trawl for VS Code

Minimal syntax highlighting for `.trawl` and `.tide` files: comments, numbers, `." text"`,
word definitions (`: name ... ;`), structure words and the built-ins listed in
`trawl/lang.py`.

## Install

`code --install-extension` needs a packaged `.vsix`, not the source folder. From this folder:

```sh
npx --yes @vscode/vsce package
code --install-extension trawl-language-basics-0.1.0.vsix
```

Or open the folder in VS Code and press **F5** to launch an Extension Development Host
with the grammar active; no packaging needed for that route.

## A quirk from the spec

Per `docs/SPEC.md` section 1, `#` starts a comment **except** on a line that also contains
`."` text. The grammar highlights such a whole line as a text line, so a `#` inside printed
text is not painted as a comment. Put comments on their own lines.

## Checking it

Open `examples/queens.trawl` in the Extension Development Host, or run the usual VS Code
extension tests. A screenshot of that file is not included in this contribution because
this change was prepared in a headless environment; the grammar itself is plain JSON and
can be reviewed directly in `syntaxes/trawl.tmLanguage.json`.
