# Spec: editor support for `.pcc` files

Status: implemented in 0.2.0.

## Purpose

A `.pcc` file should stop looking like plain text in an editor. The cheapest
honest version of that is a TextMate grammar plus a VS Code manifest, with no
language server, no diagnostics and no build step.

## Non-goals

- No LSP, no hover, no go-to-definition, no inline diagnostics.
- No semantic highlighting. The grammar is regular expressions over text and it
  will colour a keyword used as a variable name; the type checker is the only
  thing that knows better.
- No publishing to the VS Code Marketplace: that needs a Microsoft account and a
  publisher with a personal access token, so the extension is installed from the
  folder or from the `.vsix` it builds.

## Deliverables

| file | purpose |
| --- | --- |
| `editors/vscode/syntaxes/pcc.tmLanguage.json` | TextMate grammar, scope `source.pcc` |
| `editors/vscode/language-configuration.json` | comments, brackets, auto-closing pairs |
| `editors/vscode/package.json` | VS Code extension manifest, `.pcc` mapped to the grammar |
| `editors/README.md` | how to install it from the folder, and how to use the grammar elsewhere |

## Grammar coverage

- comments: `//` to end of line
- keywords from `src/pcc/lexer.py`: `fn var if else while invariant variant
  return assert print requires ensures true false int bool`
- contract clauses get their own scopes (`requires`, `ensures`, `invariant`,
  `variant`) so a theme can colour them apart from control flow
- types (`int`, `bool`) and array types (`int[4]`)
- numbers, operators, function names after `fn`, calls, array subscripts

## Test plan

`tests/test_editor.py` parses the JSON files, asserts every keyword in the lexer
appears in the grammar, and asserts the manifest points at files that exist.
That is the whole test: the grammar is data, and the way to check data is to
check the data, not to render a screenshot in CI.
