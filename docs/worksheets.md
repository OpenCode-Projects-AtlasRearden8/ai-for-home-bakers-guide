# Printable Worksheets, Feeding Calendar & Log Templates

## Formula worksheet

Print this page and fill in each bake. Keep a binder of completed sheets.

```
FORMULA WORKSHEET
Date: ____________  Baker: ____________

Total Flour (g): ______
Hydration %: ______
Levain % of flour: ______
Salt %: ______
Sugar %: ______
Other: ______

--- Ingredient weights (g) ---
Bread flour: ______
Whole wheat: ______
Water: ______
Active starter: ______
Salt: ______
Sugar: ______
Other: ______

--- Schedule ---
Mix time: __________
Autolyse: ______ min
Bulk ferment: ______ h
Folds: ______ x ______ min
Cold retard: ______ h
Proof: ______ h
Bake time: ______ min
Temp: ______ °F / °C

--- Results ---
Oven spring: 1 2 3 4 5
Crumb score: 1 2 3 4 5
Flavor: 1 2 3 4 5
Notes: ______________________________________
```

## Feeding calendar (14-day)

Print one per month. Mark feeds with ✓.

```
       Mon  Tue  Wed  Thu  Fri  Sat  Sun
Week 1:  __   __   __   __   __   __   __
Week 2:  __   __   __   __   __   __   __

Starter weight: ______ g
Hydration: ______ %

Feed times: ______ AM  ______ PM
Discard: ______ g  Keep: ______ g
Flour added: ______ g
Water added: ______ g

Notes: ______________________________________
```

## Troubleshooting flowchart (text version)

```
START
│
├─ Loaf didn't rise?
│   ├─ Starter active? → NO → Feed starter, wait 4h, retry
│   │   └─ YES →
│   │       ├─ Dough temp too low? → YES → Move to warmer spot, extend ferment
│   │       │   └─ NO →
│   │       │       ├─ Not enough folds? → YES → Add coil folds next bulk
│   │       │       │   └─ NO →
│   │       │       │       └─ Flour type mismatch? → YES → Adjust hydration
│   │       │       └─ Hydration off? → YES → Check scale, recalc
│
├─ Crumb dense?
│   ├─ Gluten windowpane passed? → NO → More folds/knead
│   │   └─ YES →
│   │       ├─ Over‑proofed? → YES → Reduce proof time 30 min
│   │       │   └─ NO →
│   │       │       └─ Levain too small? → YES → Increase levain 5%
│
├─ Crust burnt?
│   ├─ Oven temp > 475°F? → YES → Lower to 450°F
│   │   └─ NO →
│   │       ├─ Covered too long? → YES → Uncover 5 min earlier
│   │       │   └─ NO →
│   │       │       └─ Dutch oven size? → YES → Use larger pot
│
├─ Flavor flat?
│   ├─ Cold retard < 12h? → YES → Extend to 24h
│   │   └─ NO →
│   │       ├─ Starter too new? → YES → Build starter 1 week before bake
│   │       │   └─ NO →
│   │       │       └─ Salt too high? → YES → Reduce to 1.8%
│
└─ Record result → Next bake
```

## Bake log template

Print multiple copies. Fill one per bake.

```
BAKE LOG
Date: __________  Formula: __________

STARTER
Weight fed: ______ g
Time fed: ______ AM/PM
Activity (1-5): __
Smell: ____________________

DOUGH
Total flour: ______ g
Hydration: ______ %
Mix start: ______ AM/PM
Autolyse: ______ min
Levain % flour: ______ %
Salt: ______ g
Sugar: ______ g

BULK FERMENT
Start: ______ AM/PM
Temp: ______ °F
Folds: ______ × ______ min
End: ______ AM/PM

COLD RETARD
Start: ______ AM/PM
Temp: ______ °F
Duration: ______ h

FINAL PROOF
Start: ______ AM/PM
Temp: ______ °F
Duration: ______ h

BAKE
Oven preheat: ______ min @ ______ °F
Covered: ______ min
Uncovered: ______ min
Internal temp: ______ °F

RESULTS
Oven spring: 1 2 3 4 5
Crumb: 1 2 3 4 5
Crust: 1 2 3 4 5
Flavor: 1 2 3 4 5
Notes: ______________________________________
```

## How to use the AI helper

The repo includes a small Python script `scripts/scale_formula.py` that reads a formula from `formulas/example.json` and prints scaled weights for any total flour amount. Run it offline:

```bash
python scripts/scale_formula.py --flour 1000
```

It outputs a ready-to-print table. The script is verified against baking science references and has unit tests.

See also the [Getting Started](getting-started.html), [Baker's Percentages](bakers-percentages.html), [Multi-Day Schedule](multi-day-scheduling.html), and [Troubleshooting](troubleshooting.html) pages.
