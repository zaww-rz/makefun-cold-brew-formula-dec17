# SPDX-License-Identifier: MIT
"""Tests for the cold brew concentrate entry (self-contained)."""

import re
from pathlib import Path

import main


def test_entry_length_and_shape():
    assert 1 <= len(main.ENTRY) <= 180
    assert "\n" not in main.ENTRY
    assert main.ENTRY.strip() == main.ENTRY


def test_render_adds_single_trailing_newline():
    rendered = main.render()
    assert rendered == main.ENTRY + "\n"
    assert rendered.endswith("\n")
    assert not rendered.endswith("\n\n")


def test_entry_has_grams_ratio_and_all_recipe_parts():
    entry = main.ENTRY
    assert re.search(r"\d+g .*coffee", entry)
    assert re.search(r"\d+g .*water", entry)
    assert "1:7" in entry  # steep ratio
    assert "coarse" in entry  # grind cue
    assert "16h" in entry  # steep time
    assert "100g concentrate + 100g" in entry  # dilution in grams
    assert "never squeeze" in entry  # anti-bitterness secret


def test_write_entry_primary(tmp_path):
    target = tmp_path / "out" / "entry.txt"
    result = main.write_entry(primary=target, fallback=tmp_path / "fb.txt")
    assert result == target
    assert target.read_text(encoding="utf-8") == main.ENTRY + "\n"


def test_write_entry_fallback_on_oserror(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    blocker = tmp_path / "blocker"
    blocker.write_text("not a directory", encoding="utf-8")
    primary = blocker / "entry.txt"  # mkdir under a file raises OSError
    fallback = Path("output/entry.txt")
    result = main.write_entry(primary=primary, fallback=fallback)
    assert result == fallback
    assert (tmp_path / "output" / "entry.txt").read_text(
        encoding="utf-8"
    ) == main.ENTRY + "\n"
