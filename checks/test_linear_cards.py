"""Checks for the linear-model cards (Week 6):
card 02 (3_Model/card02-linear-regression.ipynb), card 08, Hanif (3_Model/hanif-university-lectures.ipynb)
and card 04, Saikiran (3_Model/saikiran-school-holidays.ipynb).

Sources of truth: the prepared table, card 01's validation rows, an independent refit with numpy
on training rows only, and metrics recomputed here from the saved predictions.

Run from the repository root with:  uv run pytest checks/
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
PREP = ROOT / "0_DataPreparation"
OUT = ROOT / "3_Model"
TRAIN_END = pd.Timestamp("2017-07-31")
KAGGLE_TEST = ROOT / "data_private" / "kaggle_test.csv"

CALENDAR_EVENTS = ["is_holiday", "day_before_holiday", "christmas_eve", "new_years_eve", "KielerWoche"]
CARDS = {
    "card02": {"extra": []},
    "card08_hanif": {"extra": ["uni_lectures"]},
    "card04_saikiran": {"extra": ["school_holiday"]},
}


@pytest.fixture(scope="module")
def prepared():
    data = pd.read_csv(PREP / "prepared_data.csv", parse_dates=["Datum"])
    lectures = pd.read_csv(PREP / "hanif-university-lectures-feature.csv", parse_dates=["Datum"])
    school = pd.read_csv(PREP / "saikiran-school-holidays-feature.csv", parse_dates=["Datum"])
    merged = data.merge(lectures, on="Datum", how="left", validate="many_to_one")
    merged = merged.merge(school, on="Datum", how="left", validate="many_to_one")
    assert len(merged) == len(data) and merged["school_holiday"].notna().all()
    return merged


def _read(name, dates=True):
    path = OUT / name
    assert path.exists(), f"{path} not found: run the card's notebook first"
    return pd.read_csv(path, parse_dates=["Datum"] if dates else None)


def _design(rows, extra):
    """Same variables as the notebooks: weekday and month as 0/1 columns (one category left out), events, extras."""
    weekday = pd.get_dummies(rows["weekday_num"].astype(int), prefix="wd").reindex(columns=[f"wd_{i}" for i in range(1, 7)], fill_value=0)
    month = pd.get_dummies(rows["month"].astype(int), prefix="m").reindex(columns=[f"m_{i}" for i in range(2, 13)], fill_value=0)
    x = pd.concat([weekday, month, rows[CALENDAR_EVENTS + extra]], axis=1).astype(float)
    x.insert(0, "const", 1.0)
    return x


@pytest.mark.parametrize("card", CARDS)
def test_validation_rows_same_as_card01(card):
    valid = _read(f"{card}_validation_predictions.csv")
    card01 = _read("../2_BaselineModel/card01_validation_predictions.csv")
    assert valid["id"].is_unique
    assert sorted(valid["id"]) == sorted(card01["id"])
    assert valid["Datum"].min() == pd.Timestamp("2017-08-01") and valid["Datum"].max() == pd.Timestamp("2018-07-31")


@pytest.mark.parametrize("card", CARDS)
def test_predictions_complete_and_positive(card):
    valid = _read(f"{card}_validation_predictions.csv")
    assert valid["pred"].notna().all() and (valid["pred"] > 0).all()


@pytest.mark.parametrize("card", CARDS)
def test_predictions_equal_independent_refit_on_training_rows(card, prepared):
    """No leakage: refit with numpy least squares on rows up to 2017-07-31 only (columns that are all zero
    in a group's training rows are dropped, as a category never seen cannot be learned)."""
    extra = CARDS[card]["extra"]
    valid = _read(f"{card}_validation_predictions.csv").set_index("id")
    fit_rows = prepared[(prepared["set"] == "train") & (prepared["Datum"] <= TRAIN_END)]
    val_rows = prepared[prepared["id"].isin(valid.index)]
    expected = {}
    for group, f in fit_rows.groupby("Warengruppe"):
        xf = _design(f, extra)
        keep = xf.columns[(xf != 0).any()]
        beta, *_ = np.linalg.lstsq(xf[keep].to_numpy(), np.log(f["Umsatz"].to_numpy()), rcond=None)
        v = val_rows[val_rows["Warengruppe"] == group]
        pred = np.exp(_design(v, extra)[keep].to_numpy() @ beta)
        expected.update(dict(zip(v["id"], pred)))
    expected = pd.Series(expected).reindex(valid.index)
    assert np.allclose(valid["pred"], expected, rtol=1e-6)


@pytest.mark.parametrize("card", CARDS)
def test_metrics_reproduce(card):
    valid = _read(f"{card}_validation_predictions.csv")
    metrics = pd.read_csv(OUT / f"{card}_validation_metrics.csv")
    for group, g in list(valid.groupby("product_group")) + [("all", valid)]:
        row = metrics[metrics["product_group"] == group]
        assert len(row) == 1, group
        assert np.isclose(row["MAPE"].iloc[0], (np.abs(g["pred"] - g["Umsatz"]) / g["Umsatz"]).mean() * 100)
        assert np.isclose(row["MAE"].iloc[0], np.abs(g["pred"] - g["Umsatz"]).mean())


@pytest.mark.parametrize("card", CARDS)
def test_coefficient_for_every_feature_in_every_group(card):
    coefs = pd.read_csv(OUT / f"{card}_coefficients.csv")
    features = ["const"] + CALENDAR_EVENTS + CARDS[card]["extra"]
    for group in range(1, 6):  # seasonal bread (6) is sold on too few kinds of days for every event
        have = set(coefs.loc[coefs["Warengruppe"] == group, "feature"])
        assert set(features) <= have, (group, set(features) - have)


@pytest.mark.parametrize("card", CARDS)
def test_submission_covers_prepared_test_year(card, prepared):
    sub = _read(f"{card}_submission.csv", dates=False)
    assert list(sub.columns) == ["id", "Umsatz"]
    assert list(sub["id"]) == list(prepared.loc[prepared["set"] == "test", "id"])
    assert sub["Umsatz"].notna().all() and (sub["Umsatz"] > 0).all()


@pytest.mark.skipif(not KAGGLE_TEST.exists(), reason="download test.csv from Kaggle to data_private/kaggle_test.csv")
@pytest.mark.parametrize("card", CARDS)
def test_kaggle_file_matches_test_file(card):
    kaggle = pd.read_csv(KAGGLE_TEST)
    upload = pd.read_csv(OUT / f"{card}_submission_kaggle.csv")
    assert list(upload.columns) == ["id", "umsatz"]
    assert list(upload["id"]) == list(kaggle["id"])
    assert upload["umsatz"].notna().all() and (upload["umsatz"] > 0).all()


@pytest.mark.skipif(not KAGGLE_TEST.exists(), reason="download test.csv from Kaggle to data_private/kaggle_test.csv")
@pytest.mark.parametrize("card", CARDS)
def test_kaggle_values_equal_full_submission(card):
    """The upload must carry exactly the forecasts of the full submission, only filtered to Kaggle's ids."""
    upload = pd.read_csv(OUT / f"{card}_submission_kaggle.csv")
    full = pd.read_csv(OUT / f"{card}_submission.csv").set_index("id")["Umsatz"]
    assert np.allclose(upload["umsatz"], full.reindex(upload["id"]).to_numpy())
