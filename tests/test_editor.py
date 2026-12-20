from __future__ import annotations

import json
import re

from conftest import ROOT

from pcc.lexer import KEYWORDS

EXT = ROOT / "editors" / "vscode"
GRAMMAR = EXT / "syntaxes" / "pcc.tmLanguage.json"


def _load(path):
    return json.loads(path.read_text())


def test_grammar_has_the_expected_scope():
    grammar = _load(GRAMMAR)
    assert grammar["scopeName"] == "source.pcc"
    assert grammar["patterns"]


def test_every_keyword_is_in_the_grammar():
    text = GRAMMAR.read_text()
    missing = sorted(word for word in KEYWORDS if word not in text)
    assert not missing, missing


def test_grammar_regexes_compile():
    grammar = _load(GRAMMAR)
    for rule in grammar["repository"].values():
        for pattern in rule["patterns"]:
            re.compile(pattern["match"])


def test_manifest_points_at_files_that_exist():
    manifest = _load(EXT / "package.json")
    language = manifest["contributes"]["languages"][0]
    assert language["id"] == "pcc"
    assert ".pcc" in language["extensions"]
    assert (EXT / language["configuration"]).exists()
    grammar = manifest["contributes"]["grammars"][0]
    assert grammar["scopeName"] == "source.pcc"
    assert (EXT / grammar["path"]).exists()


def test_language_configuration_declares_comments_and_brackets():
    config = _load(EXT / "language-configuration.json")
    assert config["comments"]["lineComment"] == "//"
    assert ["{", "}"] in config["brackets"]
