"""Checks for Saikiran's school holiday feature (0_DataPreparation/saikiran-school-holidays.ipynb).

Run from the repository root with:  uv run pytest checks/
"""

from pathlib import Path

import pandas as pd
import pytest

FEATURE = Path(__file__).resolve().parents[1] / "0_DataPreparation" / "saikiran-school-holidays-feature.csv"


@pytest.fixture(scope="module")
def feature():
    return pd.read_csv(FEATURE, parse_dates=["Datum"])


def test_one_row_per_day(feature):
    days = pd.date_range("2013-07-01", "2019-07-31")
    assert len(feature) == len(days)
    assert (feature["Datum"].values == days.values).all()


def test_only_zero_and_one(feature):
    assert set(feature["school_holiday"].unique()) == {0, 1}


def test_some_known_dates(feature):
    # summer holidays 2017 in SH: 24 July to 2 September (official dates)
    flag = feature.set_index("Datum")["school_holiday"]
    assert flag["2017-07-24"] == 1
    assert flag["2017-09-02"] == 1
    assert flag["2017-07-21"] == 0
    assert flag["2017-09-04"] == 0
    # a normal school day
    assert flag["2016-11-15"] == 0
