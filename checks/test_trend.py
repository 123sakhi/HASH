"""Checks for Huie's trend feature (0_DataPreparation/huie-trend.ipynb), decision D13.

The expected values are computed with Python's datetime module, not pandas.
Run from the repository root with:  uv run pytest checks/
"""

from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import pytest

FEATURE = Path(__file__).resolve().parents[1] / "0_DataPreparation" / "huie-trend-feature.csv"
START = date(2013, 7, 1)
VALID_FREEZE = date(2017, 7, 31)   # last training day before the validation year
KAGGLE_FREEZE = date(2018, 7, 31)  # last training day before the Kaggle test year


def years_since_start(d):
    return (d - START).days / 365.25


@pytest.fixture(scope="module")
def feature():
    return pd.read_csv(FEATURE, parse_dates=["Datum"])


def test_one_row_per_day(feature):
    days = pd.date_range("2013-07-01", "2019-07-31")
    assert len(feature) == len(days)
    assert (feature["Datum"].values == days.values).all()
    assert feature.notna().all().all()


def test_trend_matches_datetime(feature):
    d, expected = START, []
    while d <= date(2019, 7, 31):
        expected.append(years_since_start(d))
        d += timedelta(days=1)
    assert feature["trend"].tolist() == pytest.approx(expected, abs=1e-12)


def test_some_known_values(feature):
    t = feature.set_index("Datum")["trend"]
    assert t["2013-07-01"] == 0
    assert t["2017-07-01"] == pytest.approx(4)  # 1,461 days = 4 x 365.25


@pytest.mark.parametrize("column, freeze", [("trend_frozen_valid", VALID_FREEZE),
                                            ("trend_frozen_kaggle", KAGGLE_FREEZE)])
def test_frozen_columns(feature, column, freeze):
    """Equal to trend up to the last training day, then held at that day's value (card 10)."""
    held = years_since_start(freeze)
    freeze_ts = pd.Timestamp(freeze)
    before = feature[feature["Datum"] <= freeze_ts]
    after = feature[feature["Datum"] > freeze_ts]
    assert (before[column] == before["trend"]).all()
    assert after[column].to_numpy() == pytest.approx([held] * len(after), abs=1e-12)
    assert feature[column].max() == pytest.approx(held, abs=1e-12)
