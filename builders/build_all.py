"""Build all 12 notebooks."""
from __future__ import annotations
import sys, importlib
from pathlib import Path

THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR))

BUILDERS = [
    "nb01_ess_mandate",
    "nb02_faostat_api",
    "nb03_production_trade",
    "nb04_fbs_sua",
    "nb05_food_security",
    "nb06_emissions",
    "nb07_methods_qa",
    "nb08_microdata",
    "nb09_wca",
    "nb10_aquastat",
    "nb11_hih_giews_amis",
    "nb12_synthesis",
]


def main():
    for name in BUILDERS:
        mod = importlib.import_module(name)
        out = mod.build()
        print(f"  ✓ {out.name}")
    print(f"\nAll {len(BUILDERS)} notebooks written to notebooks/")


if __name__ == "__main__":
    main()
