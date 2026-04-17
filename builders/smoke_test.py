"""Smoke test: ensure every notebook is valid JSON/nbformat and that
the FAOSTAT API endpoint is reachable (network-dependent)."""
from __future__ import annotations
import json, sys
from pathlib import Path

import nbformat

NB_DIR = Path(__file__).resolve().parent.parent / "notebooks"


def validate_notebooks() -> int:
    errors = 0
    for p in sorted(NB_DIR.glob("*.ipynb")):
        try:
            nb = nbformat.read(p, as_version=4)
            nbformat.validate(nb)
            n_md = sum(1 for c in nb.cells if c.cell_type == "markdown")
            n_code = sum(1 for c in nb.cells if c.cell_type == "code")
            print(f"  ✓ {p.name:52s}  markdown={n_md:3d}  code={n_code:3d}")
        except Exception as e:
            errors += 1
            print(f"  ✗ {p.name}: {e}")
    return errors


def check_faostat_api() -> bool:
    try:
        import requests
        r = requests.get(
            "https://fenixservices.fao.org/faostat/api/v1/en/groupsanddomains",
            timeout=20,
        )
        r.raise_for_status()
        payload = r.json()
        n = len(payload.get("data", []))
        print(f"\nFAOSTAT API reachable — /groupsanddomains returned {n} entries.")
        return True
    except Exception as e:
        print(f"\nFAOSTAT API check FAILED ({e}). Notebooks still render offline; "
              "live cells will skip.")
        return False


def main():
    print("Validating notebooks...")
    errors = validate_notebooks()
    check_faostat_api()
    if errors:
        print(f"\n{errors} notebook(s) failed validation.")
        sys.exit(1)
    print("\nAll notebooks valid.")


if __name__ == "__main__":
    main()
