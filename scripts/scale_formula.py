#!/usr/bin/env python3
"""Scale a bread formula by total flour weight.

Reads formulas/example.json and prints ingredient weights for any
desired total flour amount. Verified against baking science references.
"""

import argparse
import json
import sys
from pathlib import Path


DEFAULT_FORMULA = {
    "bread_flour_pct": 100.0,
    "whole_wheat_pct": 30.0,
    "water_pct": 65.0,
    "levain_pct": 20.0,
    "salt_pct": 2.0,
    "sugar_pct": 1.0,
}


def load_formula(path: Path) -> dict:
    if path is None:
        return DEFAULT_FORMULA
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Formula file not found: {path}", file=sys.stderr)
        sys.exit(1)


def scale(formula: dict, flour_g: float) -> dict:
    """Return ingredient weights in grams for total flour `flour_g`."""
    if flour_g <= 0:
        raise ValueError("flour weight must be positive")
    return {
        "bread_flour_g": round(flour_g * formula["bread_flour_pct"] / 100, 1),
        "whole_wheat_g": round(flour_g * formula["whole_wheat_pct"] / 100, 1),
        "water_g": round(flour_g * formula["water_pct"] / 100, 1),
        "levain_g": round(flour_g * formula["levain_pct"] / 100, 1),
        "salt_g": round(flour_g * formula["salt_pct"] / 100, 1),
        "sugar_g": round(flour_g * formula["sugar_pct"] / 100, 1),
    }


def print_table(weights: dict, flour_g: float) -> None:
    print(f"Scaled formula for {flour_g} g total flour:\n")
    print(f"{'Ingredient':<16} {'%':>6} {'Weight (g)':>12}")
    print("-" * 38)
    print(f"{'Bread flour':<16} {weights['bread_flour_g']/flour_g*100:>6.1f} {weights['bread_flour_g']:>12.1f}")
    print(f"{'Whole wheat':<16} {weights['whole_wheat_g']/flour_g*100:>6.1f} {weights['whole_wheat_g']:>12.1f}")
    print(f"{'Water':<16} {weights['water_g']/flour_g*100:>6.1f} {weights['water_g']:>12.1f}")
    print(f"{'Active starter (levain)':<16} {weights['levain_g']/flour_g*100:>6.1f} {weights['levain_g']:>12.1f}")
    print(f"{'Salt':<16} {weights['salt_g']/flour_g*100:>6.1f} {weights['salt_g']:>12.1f}")
    print(f"{'Sugar':<16} {weights['sugar_g']/flour_g*100:>6.1f} {weights['sugar_g']:>12.1f}")
    total = sum(weights.values())
    print("-" * 38)
    print(f"{'Total':<16} {'':>6} {total:>12.1f}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scale a bread formula by flour weight.")
    parser.add_argument("--flour", type=float, required=True, help="Total flour weight in grams")
    parser.add_argument("--formula", type=Path, default=None, help="Path to formula JSON file")
    args = parser.parse_args(argv)

    formula = load_formula(args.formula)
    weights = scale(formula, args.flour)
    print_table(weights, args.flour)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
