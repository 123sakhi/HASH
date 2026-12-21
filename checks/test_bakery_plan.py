"""Checks for card 13 (3_Model/card13-bakery-plan.ipynb): baking plan = forecast x margin for fresh goods.

The cost changes in card13_margin_test.csv are recomputed here from the saved forecasts and margins.
Run from the repository root with:  uv run pytest checks/
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "3_Model"
PREP = ROOT / "0_DataPreparation"
NAMES = {1: "Bread", 2: "Rolls", 3: "Croissants"}


def _read(name):
    path = OUT / name
    assert path.exists(), "run 3_Model/card13-bakery-plan.ipynb first"
    return pd.read_csv(path)


def test_plan_covers_prepared_test_year():
    plan = _read("card13_bakery_plan.csv")
    test = pd.read_csv(PREP / "prepared_data.csv").query("set == 'test'")
    assert sorted(plan["id"]) == sorted(test["id"])
    assert plan.filter(regex="forecast|plan_").notna().all().all() and (plan["forecast"] > 0).all()


def test_margin_only_on_fresh_goods_and_constant_per_group():
    plan = _read("card13_bakery_plan.csv")
    for col in [c for c in plan.columns if c.startswith("plan_")]:
        ratio = plan[col] / plan["forecast"]
        other = plan["Warengruppe"] > 3
        assert np.allclose(ratio[other], 1.0), f"{col}: margin applied to a non-fresh group"
        assert (ratio[~other].round(9).groupby(plan["Warengruppe"][~other]).nunique() == 1).all(), f"{col}: margin not constant per group"


def test_higher_cost_ratio_means_larger_margin():
    plan = _read("card13_bakery_plan.csv")
    fresh = plan[plan["Warengruppe"] <= 3]
    m = {c: (fresh[c] / fresh["forecast"]).groupby(fresh["Warengruppe"]).first() for c in ["plan_k1.2", "plan_k2.0", "plan_k3.0"]}
    assert (m["plan_k1.2"] <= m["plan_k2.0"]).all() and (m["plan_k2.0"] <= m["plan_k3.0"]).all()


def test_three_test_years_both_rules():
    table = _read("card13_margin_test.csv")
    assert set(table["test year"]) == {"2015/16", "2016/17", "2017/18"}
    assert set(table["rule"]) == {"A", "B"} and len(table) == 3 * 3 * 2


def test_test_forecasts_use_only_earlier_years():
    rows = _read("card13_test_forecasts.csv")
    starts = {"2015/16": "2015-08-01", "2016/17": "2016-08-01", "2017/18": "2017-08-01"}
    for year, r in rows.groupby("test_year"):
        assert (pd.to_datetime(r["Datum"]) >= pd.Timestamp(starts[year])).all()
    assert rows.groupby("test_year").size().eq(rows.groupby("test_year")["id"].nunique()).all()


def test_cost_changes_recompute_from_saved_forecasts():
    """Independent recomputation: cost = k x euros short + euros left over, plan = forecast x margin."""
    table, rows = _read("card13_margin_test.csv"), _read("card13_test_forecasts.csv")
    for _, t in table.iterrows():
        r = rows[rows["test_year"] == t["test year"]]
        margin = r["Warengruppe"].map({g: t[f"margin {n}"] for g, n in NAMES.items()})
        cost = lambda plan: (t["k"] * (r["Umsatz"] - plan).clip(lower=0) + (plan - r["Umsatz"]).clip(lower=0)).sum()
        # margins are stored rounded to 3 decimals, so allow a small tolerance
        assert abs(100 * (cost(r["forecast"] * margin) / cost(r["forecast"]) - 1) - t["cost change %"]) < 0.5
