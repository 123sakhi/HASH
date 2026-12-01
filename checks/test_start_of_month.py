"""Checks for Hanif's start-of-month feature (0_DataPreparation/hanif-start-of-month.ipynb), decision D10.

Run from the repository root with:  uv run pytest checks/
"""

from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import pytest

FEATURE = Path(__file__).resolve().parents[1] / "0_DataPreparation" / "hanif-start-of-month-feature.csv"


@pytest.fixture(scope="module")
def feature():
    return pd.read_csv(FEATURE, parse_dates=["Datum"])


def test_one_row_per_day(feature):
    days = pd.date_range("2013-07-01", "2019-07-31")
    assert len(feature) == len(days)
    assert (feature["Datum"].values == days.values).all()


def test_only_zero_or_one(feature):
    assert set(feature["start_of_month"].unique()) == {0, 1}


def test_matches_python_dates(feature):
    """Independent source of truth: Python's datetime, not pandas."""
    d, expected = date(2013, 7, 1), []
    while d <= date(2019, 7, 31):
        expected.append(int(d.day <= 3))
        d += timedelta(days=1)
    assert feature["start_of_month"].tolist() == expected


def test_three_days_per_month(feature):
    per_month = feature.groupby(feature["Datum"].dt.to_period("M"))["start_of_month"].sum()
    assert len(per_month) == 73  # Jul 2013 .. Jul 2019
    assert (per_month == 3).all()


def test_some_known_dates(feature):
    flag = feature.set_index("Datum")["start_of_month"]
    assert flag["2013-07-01"] == 1  # first training day
    assert flag["2016-02-03"] == 1
    assert flag["2016-02-04"] == 0
    assert flag["2018-07-31"] == 0  # last training day
    assert flag["2019-01-01"] == 1  # New Year's Day (shop closed, flag still 1)
