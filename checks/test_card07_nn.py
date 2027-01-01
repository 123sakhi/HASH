"""Checks for card 07, lever 1 (inputs), Huie: neural network, folder 3_Model/card07_nn_huie/.
Written before the notebook (issues/07-neural-network.md). They fail until the notebook has been run.

Sources of truth: the prepared table, the trend feature file (D13), card 01's validation rows,
the card's rules (budget, split dates, inputs), and metrics recomputed here from the saved forecasts.
Nothing is imported from the card's own code.

Files the notebook must write into 3_Model/card07_nn_huie/:
  card07_features.csv               setting, feature               (the network's inputs, in order)
  card07_runs.csv                   step, setting, seed, best_epoch, refit_epochs, holdout_MAPE, valid_MAPE,
                                    es_fit_end, refit_end, es_target_mean, es_target_sd,
                                    refit_target_mean, refit_target_sd   (one row per run; step = "valid" or "kaggle")
  card07_holdout_predictions.csv    id, Datum, Warengruppe, product_group, Umsatz, setting, seed, pred
  card07_validation_predictions.csv id, Datum, Warengruppe, product_group, Umsatz, setting, seed, pred
  card07_validation_metrics.csv     setting, product_group, MAPE_mean, MAPE_spread, MAE_mean, seeds
  card07_test_predictions.csv       id, seed, pred                 (Kaggle refit, chosen setting)
  card07_submission.csv             id, Umsatz                     (mean of the 3 seeds)
  card07_submission_kaggle.csv      id, umsatz                     (only local, D12)

Run from the repository root with:  uv run pytest checks/
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
PREP = ROOT / "0_DataPreparation"
CARD = ROOT / "3_Model" / "card07_nn_huie"
KAGGLE_TEST = ROOT / "data_private" / "kaggle_test.csv"

BUDGET = 15
SEEDS = {0, 1, 2}
SETTINGS = ["first", "weather"]          # lever 1, in this order (card 07)
MAX_EPOCHS = 300
ES_FIT_END = pd.Timestamp("2016-07-31")
HOLDOUT = (pd.Timestamp("2016-08-01"), pd.Timestamp("2017-07-31"))
REFIT_END = pd.Timestamp("2017-07-31")
VALID = (pd.Timestamp("2017-08-01"), pd.Timestamp("2018-07-31"))

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
EVENTS = ["is_holiday", "day_before_holiday", "christmas_eve", "new_years_eve", "KielerWoche"]
WEATHER = ["Temperatur", "Bewoelkung", "Windgeschwindigkeit", "precipitation"]
FIRST_INPUTS = ([f"weekday_{d}" for d in WEEKDAYS] + [f"month_{m}" for m in range(1, 13)]
                + [f"group_{g}" for g in range(1, 7)] + EVENTS + ["trend_frozen"])
INPUTS = {"first": FIRST_INPUTS, "weather": FIRST_INPUTS + WEATHER}
FORBIDDEN = {"Umsatz", "id", "set", "Datum", "weather_filled"}


def _read(name, dates=False):
    path = CARD / name
    assert path.exists(), f"{path} not found: run 3_Model/card07_nn_huie/card07-nn-inputs.ipynb first"
    return pd.read_csv(path, parse_dates=["Datum"] if dates else None)


@pytest.fixture(scope="module")
def prepared():
    return pd.read_csv(PREP / "prepared_data.csv", parse_dates=["Datum"])


@pytest.fixture(scope="module")
def runs():
    return _read("card07_runs.csv")


def _mape(rows):
    return (np.abs(rows["pred"] - rows["Umsatz"]) / rows["Umsatz"]).mean() * 100


# --- inputs ---------------------------------------------------------------------------------

def test_inputs_are_the_planned_ones():
    """First network = card 10's features (30 inputs); the weather setting adds exactly the 4 weather columns."""
    features = _read("card07_features.csv")
    assert set(features["setting"]) <= set(SETTINGS)
    for setting, f in features.groupby("setting"):
        assert list(f["feature"]) == INPUTS[setting], setting
        assert not FORBIDDEN & set(f["feature"]), "target, id or date used as an input"


# --- budget and search ----------------------------------------------------------------------

def test_budget_and_seeds(runs):
    """At most 15 runs in total (Kaggle refits included); every setting has seeds 0, 1, 2; only planned settings."""
    assert len(runs) <= BUDGET, f"{len(runs)} runs, budget is {BUDGET}"
    assert set(runs["step"]) <= {"valid", "kaggle"}
    valid_runs = runs[runs["step"] == "valid"]
    assert set(valid_runs["setting"]) <= set(SETTINGS)
    assert SETTINGS[0] in set(valid_runs["setting"]), "the first network must be run"
    for setting, r in valid_runs.groupby("setting"):
        assert set(r["seed"]) == SEEDS and r["seed"].is_unique, setting
    kaggle = runs[runs["step"] == "kaggle"]
    if len(kaggle):
        assert kaggle["setting"].nunique() == 1 and set(kaggle["seed"]) == SEEDS


def test_epochs(runs):
    """Early stopping picks 1 to 300 epochs; the refit trains exactly that many."""
    assert runs["best_epoch"].between(1, MAX_EPOCHS).all()
    assert (runs["refit_epochs"] == runs["best_epoch"]).all()


# --- split and leakage ----------------------------------------------------------------------

def test_fit_ends_on_the_right_day(runs):
    valid_runs = runs[runs["step"] == "valid"]
    assert (pd.to_datetime(valid_runs["es_fit_end"]) == ES_FIT_END).all()
    assert (pd.to_datetime(valid_runs["refit_end"]) == REFIT_END).all()
    kaggle = runs[runs["step"] == "kaggle"]
    assert (pd.to_datetime(kaggle["refit_end"]) == pd.Timestamp("2018-07-31")).all()


def test_target_scaling_uses_fit_rows_only(runs, prepared):
    """Mean and sd of log(turnover) must come from the fit rows of each step, never from holdout or validation rows."""
    train = prepared[prepared["set"] == "train"]
    def stats(end):
        y = np.log(train.loc[train["Datum"] <= end, "Umsatz"])
        return y.mean(), y.std()
    es, refit, kaggle = stats(ES_FIT_END), stats(REFIT_END), stats(pd.Timestamp("2018-07-31"))
    v = runs[runs["step"] == "valid"]
    assert np.allclose(v["es_target_mean"], es[0]) and np.allclose(v["es_target_sd"], es[1], rtol=1e-3)
    assert np.allclose(v["refit_target_mean"], refit[0]) and np.allclose(v["refit_target_sd"], refit[1], rtol=1e-3)
    k = runs[runs["step"] == "kaggle"]
    assert np.allclose(k["refit_target_mean"], kaggle[0]) and np.allclose(k["refit_target_sd"], kaggle[1], rtol=1e-3)


def test_holdout_rows(prepared, runs):
    """Holdout = every training row from 2016-08-01 to 2017-07-31, for every setting and seed; none in the validation year."""
    hold = _read("card07_holdout_predictions.csv", dates=True)
    expected = set(prepared.loc[(prepared["set"] == "train") & prepared["Datum"].between(*HOLDOUT), "id"])
    for (setting, seed), h in hold.groupby(["setting", "seed"]):
        assert set(h["id"]) == expected and h["id"].is_unique, (setting, seed)
    assert hold["Datum"].max() < VALID[0]


def test_validation_rows_same_as_card01():
    valid = _read("card07_validation_predictions.csv", dates=True)
    card01 = pd.read_csv(ROOT / "2_BaselineModel" / "card01_validation_predictions.csv")
    for (setting, seed), v in valid.groupby(["setting", "seed"]):
        assert v["id"].is_unique and sorted(v["id"]) == sorted(card01["id"]), (setting, seed)
    assert valid["Datum"].min() == VALID[0] and valid["Datum"].max() == VALID[1]


def test_turnover_in_outputs_equals_prepared_table(prepared):
    """The actual sales carried in the output files must be the real ones (nothing shifted or rescaled)."""
    truth = prepared.set_index("id")["Umsatz"]
    for name in ["card07_holdout_predictions.csv", "card07_validation_predictions.csv"]:
        rows = _read(name)
        assert np.allclose(rows["Umsatz"], truth.reindex(rows["id"]).to_numpy()), name


# --- forecasts and metrics ------------------------------------------------------------------

@pytest.mark.parametrize("name", ["card07_holdout_predictions.csv", "card07_validation_predictions.csv",
                                  "card07_test_predictions.csv"])
def test_forecasts_finite_and_positive(name):
    rows = _read(name)
    assert np.isfinite(rows["pred"]).all() and (rows["pred"] > 0).all()


def test_run_mapes_reproduce(runs):
    """holdout_MAPE and valid_MAPE in the run log equal the MAPE recomputed from the saved forecasts."""
    hold = _read("card07_holdout_predictions.csv")
    valid = _read("card07_validation_predictions.csv")
    for _, run in runs[runs["step"] == "valid"].iterrows():
        h = hold[(hold["setting"] == run["setting"]) & (hold["seed"] == run["seed"])]
        v = valid[(valid["setting"] == run["setting"]) & (valid["seed"] == run["seed"])]
        assert np.isclose(run["holdout_MAPE"], _mape(h)), (run["setting"], run["seed"])
        assert np.isclose(run["valid_MAPE"], _mape(v)), (run["setting"], run["seed"])


def test_validation_metrics_reproduce():
    """Per setting and group (and 'all'): mean and spread (max - min) over the 3 seeds of MAPE, mean MAE."""
    valid = _read("card07_validation_predictions.csv")
    metrics = _read("card07_validation_metrics.csv")
    for setting, s in valid.groupby("setting"):
        for group, g in list(s.groupby("product_group")) + [("all", s)]:
            per_seed = g.groupby("seed").apply(_mape, include_groups=False)
            mae = g.groupby("seed").apply(lambda r: np.abs(r["pred"] - r["Umsatz"]).mean(), include_groups=False)
            row = metrics[(metrics["setting"] == setting) & (metrics["product_group"] == group)]
            assert len(row) == 1, (setting, group)
            assert np.isclose(row["MAPE_mean"].iloc[0], per_seed.mean())
            assert np.isclose(row["MAPE_spread"].iloc[0], per_seed.max() - per_seed.min())
            assert np.isclose(row["MAE_mean"].iloc[0], mae.mean())
            assert row["seeds"].iloc[0] == 3


# --- Kaggle file ----------------------------------------------------------------------------

def test_submission_is_mean_of_seeds_and_covers_test_year(prepared):
    sub = _read("card07_submission.csv")
    test = _read("card07_test_predictions.csv")
    assert list(sub.columns) == ["id", "Umsatz"]
    assert list(sub["id"]) == list(prepared.loc[prepared["set"] == "test", "id"])
    assert set(test["seed"]) == SEEDS
    mean = test.groupby("id")["pred"].mean()
    assert np.allclose(sub["Umsatz"], mean.reindex(sub["id"]).to_numpy())


@pytest.mark.skipif(not KAGGLE_TEST.exists(), reason="download test.csv from Kaggle to data_private/kaggle_test.csv")
def test_kaggle_file_matches_test_file_and_submission():
    kaggle = pd.read_csv(KAGGLE_TEST)
    upload = _read("card07_submission_kaggle.csv")
    full = _read("card07_submission.csv").set_index("id")["Umsatz"]
    assert list(upload.columns) == ["id", "umsatz"]
    assert list(upload["id"]) == list(kaggle["id"])
    assert np.allclose(upload["umsatz"], full.reindex(upload["id"]).to_numpy())
