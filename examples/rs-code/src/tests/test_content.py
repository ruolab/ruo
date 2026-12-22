"""Invariants of the fictional workspace and its rendering helpers."""

from __future__ import annotations

from syntax import segments, tokenize
from theme import DARK, LIGHT
from workspace import FILES, allPaths, languageOf


def test_the_tree_and_the_files_agree():
    assert set(allPaths()) == set(FILES)


def test_tokenized_lines_rebuild_the_source():
    for path, text in FILES.items():
        language = languageOf(path)
        for number, line in enumerate(text.splitlines(), start=1):
            tokens = tokenize(line, language)
            assert "".join(part for part, _kind in tokens) == line, (path, number)


def test_both_themes_define_the_same_colors():
    assert set(DARK) == set(LIGHT)


def test_segments_draw_the_composition_at_the_caret():
    parts = segments("ab = 1", "python", caret=3, composing="é")
    assert ("é", "composing", False, False) in parts
    # The text before the caret is split there, the rest follows the composition.
    assert [part for part, *_ in parts][:3] == ["ab", " ", "é"]
    assert "".join(part for part, *_ in parts) == "ab é= 1"
