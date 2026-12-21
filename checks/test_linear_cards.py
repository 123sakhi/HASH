"""Checks for the linear-model cards (Week 6):
card 02 (3_Model/card02-linear-regression.ipynb), card 08, Hanif (3_Model/hanif-university-lectures.ipynb)
card 04, Saikiran (3_Model/saikiran-school-holidays.ipynb)
card 05, Huie (3_Model/huie-weekend.ipynb: is_weekend in place of the weekday columns)
card 09, Huie (3_Model/huie-trend.ipynb: + trend, years since 2013-07-01)
card 10, Huie (3_Model/huie-frozen-trend.ipynb: + trend, held at the last training day when forecasting)
card 03 (3_Model/card03-weather.ipynb: + observed temperature, cloud cover, wind, precipitation; a best case)
card 11 (3_Model/card11-final-model.ipynb: the team's final model, + weather, school holiday and frozen trend)
and card 12 (3_Model/card12-level-last-year.ipynb: card 11 without trend; each group's level shifted to fit the last 365 training days).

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
WEATHER = ["Temperatur", "Bewoelkung", "Windgeschwindigkeit", "precipitation"]
CARDS = {
    "card02": {"extra": []},
    "card08_hanif": {"extra": ["uni_lectures"]},
    "card04_saikiran": {"extra": ["school_holiday"]},
    "card05_huie": {"extra": ["is_weekend"], "weekday": False},
    "card09_huie": {"extra": ["trend"]},
    "card10_huie": {"extra": ["trend"], "freeze_trend": True},
    "card03": {"extra": WEATHER},
    "card11": {"extra": WEATHER + ["school_holiday", "trend"], "freeze_trend": True},
    "card12": {"extra": WEATHER + ["school_holiday"], "anchor_last_year": True},
}


@pytest.fixture(scope="module")
def prepared():
    data = pd.read_csv(PREP / "prepared_data.csv", parse_dates=["Datum"])
    lectures = pd.read_csv(PREP / "hanif-university-lectures-feature.csv", parse_dates=["Datum"])
    school = pd.read_csv(PREP / "saikiran-school-holidays-feature.csv", parse_dates=["Datum"])
    weekend = pd.read_csv(PREP / "huie-is_weekend-feature.csv", parse_dates=["Datum"])
    merged = data.merge(lectures, on="Datum", how="left", validate="many_to_one")
    merged = merged.merge(school, on="Datum", how="left", validate="many_to_one")
    merged = merged.merge(weekend, on="Datum", how="left", validate="many_to_one")
    merged["trend"] = (merged["Datum"] - pd.Timestamp("2013-07-01")).dt.days / 365.25
    assert len(merged) == len(data) and merged["school_holiday"].notna().all() and merged["is_weekend"].notna().all()
    return merged


def _read(name, dates=True):
    path = OUT / name
    assert path.exists(), f"{path} not found: run the card's notebook first"
    return pd.read_csv(path, parse_dates=["Datum"] if dates else None)


def _design(rows, extra, weekday=True):
    """Same variables as the notebooks: weekday and month as 0/1 columns (one category left out), events, extras.
    weekday=False leaves the weekday columns out (card 05 uses is_weekend, passed in extra, instead)."""
    month = pd.get_dummies(rows["month"].astype(int), prefix="m").reindex(columns=[f"m_{i}" for i in range(2, 13)], fill_value=0)
    parts = [month]
    if weekday:
        parts.insert(0, pd.get_dummies(rows["weekday_num"].astype(int), prefix="wd").reindex(columns=[f"wd_{i}" for i in range(1, 7)], fill_value=0))
    x = pd.concat(parts + [rows[CALENDAR_EVENTS + extra]], axis=1).astype(float)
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
    extra, weekday = CARDS[card]["extra"], CARDS[card].get("weekday", True)
    valid = _read(f"{card}_validation_predictions.csv").set_index("id")
    fit_rows = prepared[(prepared["set"] == "train") & (prepared["Datum"] <= TRAIN_END)]
    val_rows = prepared[prepared["id"].isin(valid.index)]
    expected = {}
    for group, f in fit_rows.groupby("Warengruppe"):
        xf = _design(f, extra, weekday)
        keep = xf.columns[(xf != 0).any()]
        beta, *_ = np.linalg.lstsq(xf[keep].to_numpy(), np.log(f["Umsatz"].to_numpy()), rcond=None)
        v = val_rows[val_rows["Warengruppe"] == group]
        if CARDS[card].get("freeze_trend"):  # forecast at the level of the last training day (2017-07-31, all groups)
            v = v.assign(trend=v["trend"].clip(upper=fit_rows["trend"].max()))
        shift = 0.0
        if CARDS[card].get("anchor_last_year"):  # mean log residual over the last 365 training days of this group
            last = f[f["Datum"] > TRAIN_END - pd.Timedelta(days=365)]
            shift = np.mean(np.log(last["Umsatz"].to_numpy()) - _design(last, extra, weekday)[keep].to_numpy() @ beta)
        pred = np.exp(_design(v, extra, weekday)[keep].to_numpy() @ beta + shift)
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


def test_card09_trend_definition(prepared):
    """trend = 0 on the first day and +1 per 365.25 days (independent of the notebook)."""
    first = prepared.loc[prepared["Datum"] == pd.Timestamp("2013-07-01"), "trend"]
    assert (first == 0).all()
    assert np.isclose(prepared.loc[prepared["Datum"] == pd.Timestamp("2017-07-01"), "trend"].iloc[0], 1461 / 365.25)


def test_card05_has_no_weekday_columns():
    """Card 05 replaces the weekday columns: none may be left, and is_weekend must be there."""
    features = set(pd.read_csv(OUT / "card05_huie_coefficients.csv")["feature"])
    assert not {f for f in features if f.startswith("wd_")}
    assert "is_weekend" in features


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


def test_card03_weather_complete_and_filled_days_flagged(prepared):
    """Card 03: no missing weather value in validation or test rows; filled days carry weather_filled (D2);
    precipitation is 0/1 (D3)."""
    rows = prepared[(prepared["Datum"] > TRAIN_END)]
    assert rows[WEATHER].notna().all().all(), "missing weather in validation or test rows"
    assert set(prepared["weather_filled"].unique()) <= {0, 1, True, False}
    assert set(prepared["precipitation"].unique()) <= {0, 1}
    days = prepared.drop_duplicates("Datum")
    assert 0 < days["weather_filled"].astype(int).sum() <= 40, "D2 expects only a few filled days"


def test_card03_weather_matches_raw_file(prepared):
    """weather_filled is 1 exactly on days where the raw wetter.csv lacks temperature, cloud cover or wind,
    and on all other days the three values equal the raw file (D2)."""
    cols = ["Temperatur", "Bewoelkung", "Windgeschwindigkeit"]
    raw = pd.read_csv("https://raw.githubusercontent.com/opencampus-sh/intro-to-data-science-and-ml/main/data/bakery/wetter.csv",
                      parse_dates=["Datum"])
    days = prepared.drop_duplicates("Datum").merge(raw[["Datum"] + cols], on="Datum", how="left", suffixes=("", "_raw"))
    filled = days["weather_filled"].astype(bool)
    raw_missing = days[[c + "_raw" for c in cols]].isna().any(axis=1)
    assert (filled == raw_missing).all(), "weather_filled does not match the raw file"
    for c in cols:
        assert np.allclose(days.loc[~filled, c], days.loc[~filled, c + "_raw"]), c
