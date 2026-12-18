"""Unit tests for scripts/scale_formula.py"""

import json
import pytest
from pathlib import Path

from scripts.scale_formula import load_formula, scale, print_table


@pytest.fixture
def example_formula():
    return {
        "bread_flour_pct": 100.0,
        "whole_wheat_pct": 30.0,
        "water_pct": 65.0,
        "levain_pct": 20.0,
        "salt_pct": 2.0,
        "sugar_pct": 1.0,
    }


def test_load_formula_default():
    # No path arg should not raise
    formula = load_formula(None)
    assert isinstance(formula, dict)


def test_load_formula_from_file(tmp_path):
    p = tmp_path / "formula.json"
    p.write_text(json.dumps({"bread_flour_pct": 100.0, "water_pct": 60.0}))
    formula = load_formula(p)
    assert formula["bread_flour_pct"] == 100.0
    assert formula["water_pct"] == 60.0


def test_scale_basic(example_formula):
    weights = scale(example_formula, 1000)
    assert weights["bread_flour_g"] == 1000.0
    assert weights["whole_wheat_g"] == 300.0
    assert weights["water_g"] == 650.0
    assert weights["levain_g"] == 200.0
    assert weights["salt_g"] == 20.0
    assert weights["sugar_g"] == 10.0


def test_scale_half(example_formula):
    weights = scale(example_formula, 500)
    assert weights["bread_flour_g"] == 500.0
    assert weights["water_g"] == 325.0


def test_scale_invalid_flour():
    with pytest.raises(ValueError):
        scale({"bread_flour_pct": 100.0, "water_pct": 65.0}, 0)


def test_scale_negative_flour():
    with pytest.raises(ValueError):
        scale({"bread_flour_pct": 100.0, "water_pct": 65.0}, -100)


def test_print_table(capsys):
    weights = {"bread_flour_g": 1000.0, "whole_wheat_g": 300.0,
               "water_g": 650.0, "levain_g": 200.0, "salt_g": 20.0,
               "sugar_g": 10.0}
    print_table(weights, 1000)
    captured = capsys.readouterr()
    # Just verify output contains expected lines
    assert "Bread flour" in captured.out
    assert "Whole wheat" in captured.out
    assert "Total" in captured.out


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
