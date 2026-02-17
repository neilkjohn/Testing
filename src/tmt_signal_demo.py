#!/usr/bin/env python3
"""Quick TMT signal demo for equity-research style screening.

This script reads a CSV of company-level quarterly metrics and computes a
simple composite score. It is intentionally lightweight (stdlib only) so it is
quick to run and easy to modify with Codex.
"""

from __future__ import annotations

import csv
from pathlib import Path
from statistics import mean

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "sample_tmt_companies.csv"


def pct_change(current: float, previous: float) -> float:
    if previous == 0:
        return 0.0
    return ((current - previous) / previous) * 100.0


def score_company(row: dict[str, str]) -> dict[str, float | str]:
    rev_growth = pct_change(float(row["revenue_q"],), float(row["revenue_q_minus_1"]))
    ebitda_margin_change = float(row["ebitda_margin_q"]) - float(row["ebitda_margin_q_minus_1"])
    pe_discount = float(row["sector_pe"]) - float(row["company_pe"])

    # Very simple weighted score to demonstrate codable workflow.
    score = (0.45 * rev_growth) + (0.35 * ebitda_margin_change) + (0.20 * pe_discount)

    return {
        "company": row["company"],
        "rev_growth_pct": rev_growth,
        "ebitda_margin_change_pp": ebitda_margin_change,
        "pe_discount": pe_discount,
        "score": score,
    }


def load_rows(file_path: Path) -> list[dict[str, str]]:
    with file_path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def main() -> None:
    rows = load_rows(DATA_FILE)
    scored = [score_company(r) for r in rows]
    ranked = sorted(scored, key=lambda x: x["score"], reverse=True)

    print("TMT QUICK SIGNAL RANKING")
    print("=" * 70)
    print(f"Universe size: {len(ranked)}")
    print(f"Average score: {mean(float(x['score']) for x in ranked):.2f}")
    print("-" * 70)

    for idx, company in enumerate(ranked, start=1):
        print(
            f"{idx:>2}. {company['company']:<14} "
            f"Score={company['score']:+6.2f} | "
            f"RevGrowth={company['rev_growth_pct']:+6.2f}% | "
            f"EBITDA Δ={company['ebitda_margin_change_pp']:+5.2f}pp | "
            f"P/E Discount={company['pe_discount']:+5.2f}"
        )


if __name__ == "__main__":
    main()
