# Editor support

`.pcc` files are plain text by default. This directory gives them a TextMate
grammar, so they get comments, keywords, contract clauses, types and numbers
coloured in any editor that speaks TextMate, plus a VS Code manifest that maps
the extension.

```
editors/vscode/
  package.json                 the VS Code extension manifest
  language-configuration.json  comments, brackets, auto-closing pairs
  syntaxes/pcc.tmLanguage.json the grammar, scope source.pcc
```

## VS Code

From a checkout of this repository:

```
cp -r editors/vscode ~/.vscode/extensions/pcc-lab-0.2.0
```

then reload the window. To build a `.vsix` instead, run `npx @vscode/vsce package`
inside `editors/vscode/` and install the file it produces.

It is not published to the VS Code Marketplace. That needs a Microsoft account
and a publisher with a personal access token, and this is a lab rather than a
product.

## Other editors

The grammar is a plain `.tmLanguage.json` file, so it also works in TextMate,
Sublime Text, and Neovim through `nvim-treesitter`'s TextMate support or a
`vscode-textmate` based plugin. Point the editor at
`editors/vscode/syntaxes/pcc.tmLanguage.json` and use the scope `source.pcc`.

## What it colours

- comments (`//` to end of line)
- `fn`, `var`, `if`, `else`, `while`, `return`, `assert`, `print`
- the contract clauses `requires`, `ensures`, `invariant`, `variant`, kept
  separate from control flow so a theme can colour them apart
- types `int` and `bool`, and array types such as `int[4]`
- numbers, operators, function names after `fn`, and calls
- `result` inside `ensures`

## What it does not do

It is regular expressions over text. There is no language server, no hover, no
go-to-definition and no diagnostics, and a keyword used as a variable name will
still be coloured as a keyword. The type checker is the only thing that knows
better, and it is not in your editor.
