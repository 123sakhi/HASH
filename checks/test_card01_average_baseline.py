"""Checks for experiment card 01, the end-to-end average baseline
(output of 2_BaselineModel/card01-average-baseline.ipynb).

Sources of truth: the prepared table (ids, rows per period), the split definition (B1),
an independent recomputation of the averages from training rows only, and metrics
recomputed here from the saved predictions.

Run from the repository root with:  uv run pytest checks/
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
PREPARED = ROOT / "0_DataPreparation" / "prepared_data.csv"
OUT = ROOT / "2_BaselineModel"
TRAIN_END = pd.Timestamp("2017-07-31")
VALID_START, VALID_END = pd.Timestamp("2017-08-01"), pd.Timestamp("2018-07-31")


def _read(name, dates=True):
    path = OUT / name
    assert path.exists(), f"{path} not found: run card01-average-baseline.ipynb first"
    return pd.read_csv(path, parse_dates=["Datum"] if dates else None)


@pytest.fixture(scope="module")
def prepared():
    return pd.read_csv(PREPARED, parse_dates=["Datum"])


@pytest.fixture(scope="module")
def valid():
    return _read("card01_validation_predictions.csv")


@pytest.fixture(scope="module")
def submission():
    return _read("card01_submission.csv", dates=False)


def test_validation_rows_are_the_validation_year(prepared, valid):
    expected = prepared[(prepared["set"] == "train") & prepared["Datum"].between(VALID_START, VALID_END)]
    assert len(valid) == len(expected)
    assert valid["id"].is_unique
    assert sorted(valid["id"]) == sorted(expected["id"])
    assert valid["Datum"].min() == VALID_START and valid["Datum"].max() == VALID_END


def test_validation_predictions_complete_and_positive(valid):
    assert valid["pred_card01"].notna().all()
    assert (valid["pred_card01"] > 0).all()


def test_predictions_use_training_years_only(prepared, valid):
    """No leakage: recompute the averages from training rows (up to 2017-07-31) only.
    Every validation prediction must equal that average (with the documented fallbacks)."""
    fit = prepared[(prepared["set"] == "train") & (prepared["Datum"] <= TRAIN_END)]
    level1 = fit.groupby(["Warengruppe", "weekday_num", "month"])["Umsatz"].mean()
    level2 = fit.groupby(["Warengruppe", "month"])["Umsatz"].mean()
    level3 = fit.groupby("Warengruppe")["Umsatz"].mean()
    v = valid.merge(prepared[["id", "weekday_num", "month"]], on="id")
    expected = []
    for w, d, m in zip(v["Warengruppe"], v["weekday_num"], v["month"]):
        if (w, d, m) in level1.index:
            expected.append(level1[(w, d, m)])
        elif (w, m) in level2.index:
            expected.append(level2[(w, m)])
        else:
            expected.append(level3[w])
    assert np.allclose(v["pred_card01"], expected)


def test_metrics_reproduce(valid):
    """Saved MAPE/MAE per group and overall equal a recomputation from the saved predictions."""
    metrics = pd.read_csv(OUT / "card01_validation_metrics.csv")
    groups = list(valid.groupby("Warengruppe")) + [("all", valid)]
    for model, col in [("card01", "pred_card01"), ("naive", "pred_naive")]:
        for group, g in groups:
            row = metrics[(metrics["model"] == model) & (metrics["Warengruppe"].astype(str) == str(group))]
            assert len(row) == 1, (model, group)
            mape = (np.abs(g[col] - g["Umsatz"]) / g["Umsatz"]).mean() * 100
            mae = np.abs(g[col] - g["Umsatz"]).mean()
            assert np.isclose(row["MAPE"].iloc[0], mape)
            assert np.isclose(row["MAE"].iloc[0], mae)


def test_naive_reproduces_logged_value(valid):
    """The naive forecast must reproduce the 22.4 % from experiments/LOG.md (2026-11-17)."""
    mape = (np.abs(valid["pred_naive"] - valid["Umsatz"]) / valid["Umsatz"]).mean() * 100
    assert round(mape, 1) == 22.4


def test_submission_matches_test_ids(prepared, submission):
    expected = prepared.loc[prepared["set"] == "test", "id"]
    assert list(submission.columns) == ["id", "Umsatz"]
    assert len(submission) == 1948
    assert list(submission["id"]) == list(expected)


def test_submission_plausible(prepared, submission):
    assert submission["Umsatz"].notna().all()
    assert (submission["Umsatz"] > 0).all()
    max_train = prepared.loc[prepared["set"] == "train", "Umsatz"].max()
    assert submission["Umsatz"].max() < max_train


# --- Kaggle test file (kept out of the repository: data_private/kaggle_test.csv) ---------------
KAGGLE_TEST = ROOT / "data_private" / "kaggle_test.csv"
needs_kaggle_file = pytest.mark.skipif(not KAGGLE_TEST.exists(),
                                       reason="download test.csv from Kaggle to data_private/kaggle_test.csv")


@needs_kaggle_file
def test_every_kaggle_id_has_a_prediction(submission):
    """Source of truth: Kaggle's own test file. Our prepared test year must cover every id in it."""
    kaggle = pd.read_csv(KAGGLE_TEST)
    assert kaggle["id"].is_unique
    assert set(kaggle["id"]) <= set(submission["id"])


@needs_kaggle_file
def test_kaggle_submission_matches_test_file():
    """The file to upload has exactly Kaggle's ids, once each, in Kaggle's order, with plausible values."""
    kaggle = pd.read_csv(KAGGLE_TEST)
    path = OUT / "card01_submission_kaggle.csv"
    assert path.exists(), "run card01-average-baseline.ipynb with the Kaggle test file in data_private/"
    upload = pd.read_csv(path)
    assert list(upload.columns) == ["id", "umsatz"]  # header as on the competition's Evaluation page
    assert list(upload["id"]) == list(kaggle["id"])
    assert upload["umsatz"].notna().all() and (upload["umsatz"] > 0).all()
