"""Checks for Huie's weekend feature (0_DataPreparation/huie-is_weekend.ipynb), decision D9.

Run from the repository root with:  uv run pytest checks/
"""

import calendar
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import pytest

FEATURE = Path(__file__).resolve().parents[1] / "0_DataPreparation" / "huie-is_weekend-feature.csv"


@pytest.fixture(scope="module")
def feature():
    return pd.read_csv(FEATURE, parse_dates=["Datum"])


def test_one_row_per_day(feature):
    days = pd.date_range("2013-07-01", "2019-07-31")
    assert len(feature) == len(days)
    assert (feature["Datum"].values == days.values).all()


def test_matches_python_calendar(feature):
    """Independent source of truth: Python's calendar module, not pandas."""
    d, expected = date(2013, 7, 1), []
    while d <= date(2019, 7, 31):
        expected.append(int(calendar.weekday(d.year, d.month, d.day) >= 5))
        d += timedelta(days=1)
    assert feature["is_weekend"].tolist() == expected


def test_some_known_dates(feature):
    flag = feature.set_index("Datum")["is_weekend"]
    assert flag["2013-07-06"] == 1  # Saturday
    assert flag["2017-12-24"] == 1  # Sunday (Christmas Eve)
    assert flag["2018-07-31"] == 0  # Tuesday, last training day
    assert flag["2018-10-03"] == 0  # Wednesday, public holiday: stays 0 (D9)
