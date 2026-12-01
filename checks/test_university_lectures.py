"""Checks for Hanif's university lecture feature (0_DataPreparation/hanif-university-lectures.ipynb), decision D11.

Run from the repository root with:  uv run pytest checks/
"""

from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import pytest

PREP = Path(__file__).resolve().parents[1] / "0_DataPreparation"
DATES = PREP / "hanif-university-lecture-dates.csv"
FEATURE = PREP / "hanif-university-lectures-feature.csv"


@pytest.fixture(scope="module")
def dates():
    return pd.read_csv(DATES, parse_dates=["lectures_start", "lectures_end", "christmas_break_start", "christmas_break_end"])


@pytest.fixture(scope="module")
def feature():
    return pd.read_csv(FEATURE, parse_dates=["Datum"])


def test_semesters_are_ordered_and_do_not_overlap(dates):
    assert (dates["lectures_start"] < dates["lectures_end"]).all()
    assert (dates["lectures_start"].iloc[1:].values > dates["lectures_end"].iloc[:-1].values).all()
    # lecture periods last 14 to 19 weeks
    weeks = (dates["lectures_end"] - dates["lectures_start"]).dt.days / 7
    assert weeks.between(14, 19).all(), weeks.tolist()


def test_christmas_break_inside_winter_lectures(dates):
    w = dates.dropna(subset=["christmas_break_start"])
    assert (w["christmas_break_start"] > w["lectures_start"]).all()
    assert (w["christmas_break_end"] < w["lectures_end"]).all()
    assert w["semester"].str.startswith("WS").all()


def test_one_row_per_day(feature):
    days = pd.date_range("2013-07-01", "2019-07-31")
    assert len(feature) == len(days)
    assert (feature["Datum"].values == days.values).all()
    assert set(feature["uni_lectures"].unique()) == {0, 1}


def test_matches_independent_calculation(dates, feature):
    """Independent source of truth: rebuild the flag with Python dates from the dates table."""
    periods = [(r.lectures_start.date(), r.lectures_end.date(),
                r.christmas_break_start.date() if pd.notna(r.christmas_break_start) else None,
                r.christmas_break_end.date() if pd.notna(r.christmas_break_end) else None)
               for r in dates.itertuples()]
    d, expected = date(2013, 7, 1), []
    while d <= date(2019, 7, 31):
        on = any(s <= d <= e and not (cs and cs <= d <= ce) for s, e, cs, ce in periods)
        expected.append(int(on))
        d += timedelta(days=1)
    assert feature["uni_lectures"].tolist() == expected


def test_known_dates(feature):
    flag = feature.set_index("Datum")["uni_lectures"]
    assert flag["2014-05-15"] == 1   # summer semester 2014 (CAU: 07.04.–27.07.2014)
    assert flag["2014-08-15"] == 0   # summer break
    assert flag["2015-10-16"] == 0   # Friday before lectures start (19.10.2015)
    assert flag["2015-10-19"] == 1   # first lecture day WS 2015/16
    assert flag["2013-12-30"] == 0   # Christmas break (23.12.2013–06.01.2014)
    assert flag["2014-02-18"] == 0   # day after WS 2013/14 ends (17.02.2014)


def test_effects_file():
    """The saved effects table: 5 product groups x 2 kinds of controls, ranges around each effect."""
    eff = pd.read_csv(PREP / "hanif-university-lectures-effects.csv")
    assert len(eff) == 10
    assert set(eff["controls"]) == {"same week of year", "same month"}
    assert (eff["ci_low_%"] <= eff["effect_%"]).all() and (eff["effect_%"] <= eff["ci_high_%"]).all()
    assert (eff["significant_5pct"] == (eff["p_value"] < 0.05)).all()
