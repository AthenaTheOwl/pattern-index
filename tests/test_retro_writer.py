from pathlib import Path

from pattern_index.retro.writer import build_retro


def test_build_retro_counts_checked_in_corpus() -> None:
    retro = build_retro("2026-Q4", Path("patterns"))

    assert "Applications reviewed: 15" in retro
    assert "- eval-as-gate: 5" in retro
    assert "- worked: 11" in retro
    assert "- did-not-work: 2" in retro
    assert "- abandoned: 2" in retro
    assert "- still-open:" not in retro


def test_build_retro_reports_illustrative_seed_rows() -> None:
    retro = build_retro("2026-Q3", Path("patterns"))

    assert (
        "- Illustrative seed rows (provenance: seed-illustrative): 10 of 15 "
        "(10 closed, 6 worked)"
    ) in retro
