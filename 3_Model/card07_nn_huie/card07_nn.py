"""Card 07, lever 1 (inputs), Huie: code for the neural network.

Self-contained (no imports from other cards). Used by card07-nn-inputs.ipynb in the same folder.
Rules (inputs, network, split, budget) are fixed in issues/07-neural-network.md.
"""

from pathlib import Path

import numpy as np
import pandas as pd

# ---------------------------------------------------------------- paths and fixed settings
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PREP = ROOT / "0_DataPreparation"

ES_FIT_END = pd.Timestamp("2016-07-31")                              # step a: fit rows end here
HOLDOUT = (pd.Timestamp("2016-08-01"), pd.Timestamp("2017-07-31"))   # step a: early stopping looks here
REFIT_END = pd.Timestamp("2017-07-31")                               # step b: same fit rows as card 10
VALID = (pd.Timestamp("2017-08-01"), pd.Timestamp("2018-07-31"))     # card 01's validation rows
KAGGLE_END = pd.Timestamp("2018-07-31")                              # step c: all training data

MAX_EPOCHS, BATCH_SIZE, LEARNING_RATE, PATIENCE = 300, 32, 0.001, 20

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
GROUPS = ["Bread", "Rolls", "Croissants", "Confectionery", "Cakes", "Seasonal bread"]
EVENTS = ["is_holiday", "day_before_holiday", "christmas_eve", "new_years_eve", "KielerWoche"]
WEATHER = ["Temperatur", "Bewoelkung", "Windgeschwindigkeit", "precipitation"]
SETTINGS = {"first": [], "weather": WEATHER}   # lever 1: extra inputs on top of card 10's features


# ---------------------------------------------------------------- data
def load_data():
    """Prepared table + trend feature (D13). One row per date and product group."""
    data = pd.read_csv(PREP / "prepared_data.csv", parse_dates=["Datum"])
    trend = pd.read_csv(PREP / "huie-trend-feature.csv", parse_dates=["Datum"])
    merged = data.merge(trend, on="Datum", how="left", validate="many_to_one")
    assert len(merged) == len(data) and merged["trend"].notna().all()
    return merged


def trend_on(data, day):
    """The trend value of one day (years since 2013-07-01)."""
    return (day - pd.Timestamp("2013-07-01")).days / 365.25


def with_held_trend(rows, fit_end, data):
    """Add `trend_frozen`: the trend held at the last day of the fit rows (card 10, D13)."""
    return rows.assign(trend_frozen=rows["trend"].clip(upper=trend_on(data, fit_end)))


# ---------------------------------------------------------------- inputs
def input_names(setting):
    return ([f"weekday_{d}" for d in WEEKDAYS] + [f"month_{m}" for m in range(1, 13)]
            + [f"group_{g}" for g in range(1, 7)] + EVENTS + ["trend_frozen"] + SETTINGS[setting])


def inputs(rows, setting):
    """One row of numbers per data row. Categories one-hot with all levels kept (fixed order, so
    training and forecast rows always get the same columns)."""
    weekday = pd.get_dummies(pd.Categorical(rows["weekday"], categories=WEEKDAYS), prefix="weekday")
    month = pd.get_dummies(pd.Categorical(rows["month"].astype(int), categories=range(1, 13)), prefix="month")
    group = pd.get_dummies(pd.Categorical(rows["Warengruppe"].astype(int), categories=range(1, 7)), prefix="group")
    other = rows[EVENTS + ["trend_frozen"] + SETTINGS[setting]].reset_index(drop=True)
    x = pd.concat([weekday, month, group, other], axis=1).astype("float32")
    assert list(x.columns) == input_names(setting) and not x.isna().any().any()
    return x.to_numpy()


# ---------------------------------------------------------------- target scaling
def target_stats(fit_rows):
    """Mean and standard deviation of log(turnover), from the fit rows only."""
    y = np.log(fit_rows["Umsatz"])
    return float(y.mean()), float(y.std())


def scale(rows, stats):
    return ((np.log(rows["Umsatz"].to_numpy()) - stats[0]) / stats[1]).astype("float32")


def unscale(z, stats):
    """Network output -> turnover in euros."""
    return np.exp(np.asarray(z).ravel() * stats[1] + stats[0])


# ---------------------------------------------------------------- network
def build_network(n_inputs, seed):
    import keras
    keras.utils.set_random_seed(seed)   # same seed -> same start weights and same batch order
    model = keras.Sequential([
        keras.Input(shape=(n_inputs,)),
        keras.layers.BatchNormalization(),
        keras.layers.Dense(16, activation="relu"),
        keras.layers.Dense(16, activation="relu"),
        keras.layers.Dense(1),
    ])
    model.compile(optimizer=keras.optimizers.Adam(learning_rate=LEARNING_RATE), loss="mse")
    return model


def _enable_determinism():
    import tensorflow as tf
    tf.config.experimental.enable_op_determinism()


# ---------------------------------------------------------------- one run = early stopping + refit
def run(data, setting, seed):
    """Step a (fit to 2016-07-31, early stopping on the holdout year) and step b (refit to 2017-07-31
    with the best epoch count, forecast card 01's validation rows). Counts as one run of the budget."""
    import keras
    _enable_determinism()
    train = data[data["set"] == "train"]

    # step a: early stopping
    fit = with_held_trend(train[train["Datum"] <= ES_FIT_END], ES_FIT_END, data)
    hold = with_held_trend(train[train["Datum"].between(*HOLDOUT)], ES_FIT_END, data)
    assert fit["Datum"].max() == ES_FIT_END and hold["Datum"].min() > ES_FIT_END
    assert np.isclose(hold["trend_frozen"].max(), trend_on(data, ES_FIT_END))
    es_stats = target_stats(fit)
    model = build_network(len(input_names(setting)), seed)
    stop = keras.callbacks.EarlyStopping(monitor="val_loss", patience=PATIENCE, restore_best_weights=True)
    history = model.fit(inputs(fit, setting), scale(fit, es_stats),
                        validation_data=(inputs(hold, setting), scale(hold, es_stats)),
                        epochs=MAX_EPOCHS, batch_size=BATCH_SIZE, callbacks=[stop], verbose=0)
    losses = pd.DataFrame({"epoch": np.arange(1, len(history.history["loss"]) + 1),
                           "train_loss": history.history["loss"], "holdout_loss": history.history["val_loss"]})
    best_epoch = int(losses.loc[losses["holdout_loss"].idxmin(), "epoch"])
    hold_pred = hold.assign(pred=unscale(model.predict(inputs(hold, setting), verbose=0), es_stats))

    # step b: refit on the same rows as card 10, forecast the validation year
    refit = with_held_trend(train[train["Datum"] <= REFIT_END], REFIT_END, data)
    valid = with_held_trend(train[train["Datum"].between(*VALID)], REFIT_END, data)
    assert np.allclose(valid["trend_frozen"], valid["trend_frozen_valid"])   # the D13 column
    refit_stats = target_stats(refit)
    model = build_network(len(input_names(setting)), seed)
    model.fit(inputs(refit, setting), scale(refit, refit_stats), epochs=best_epoch, batch_size=BATCH_SIZE, verbose=0)
    valid_pred = valid.assign(pred=unscale(model.predict(inputs(valid, setting), verbose=0), refit_stats))

    info = {"step": "valid", "setting": setting, "seed": seed, "best_epoch": best_epoch, "refit_epochs": best_epoch,
            "epochs_trained": len(losses), "holdout_MAPE": mape(hold_pred), "valid_MAPE": mape(valid_pred),
            "es_fit_end": ES_FIT_END.date(), "refit_end": REFIT_END.date(),
            "es_target_mean": es_stats[0], "es_target_sd": es_stats[1],
            "refit_target_mean": refit_stats[0], "refit_target_sd": refit_stats[1]}
    return info, losses.assign(setting=setting, seed=seed), hold_pred, valid_pred


def kaggle_run(data, setting, seed, epochs):
    """Step c: refit on all training data (to 2018-07-31) and forecast the test year."""
    _enable_determinism()
    train = with_held_trend(data[data["set"] == "train"], KAGGLE_END, data)
    test = with_held_trend(data[data["set"] == "test"], KAGGLE_END, data)
    assert np.allclose(test["trend_frozen"], test["trend_frozen_kaggle"])
    stats = target_stats(train)
    model = build_network(len(input_names(setting)), seed)
    model.fit(inputs(train, setting), scale(train, stats), epochs=epochs, batch_size=BATCH_SIZE, verbose=0)
    pred = test[["id"]].assign(seed=seed, pred=unscale(model.predict(inputs(test, setting), verbose=0), stats))
    info = {"step": "kaggle", "setting": setting, "seed": seed, "best_epoch": epochs, "refit_epochs": epochs,
            "refit_end": KAGGLE_END.date(), "refit_target_mean": stats[0], "refit_target_sd": stats[1]}
    return info, pred


# ---------------------------------------------------------------- metrics
def mape(rows, col="pred"):
    return float((np.abs(rows[col] - rows["Umsatz"]) / rows["Umsatz"]).mean() * 100)


def metrics_over_seeds(preds):
    """Per setting and product group (and 'all'): MAPE mean and spread (max - min) over seeds, mean MAE."""
    out = []
    for setting, s in preds.groupby("setting"):
        for group, g in [(grp, s[s["product_group"] == grp]) for grp in GROUPS] + [("all", s)]:
            per_seed = g.groupby("seed").apply(mape, include_groups=False)
            mae = g.groupby("seed").apply(lambda r: np.abs(r["pred"] - r["Umsatz"]).mean(), include_groups=False)
            out.append({"setting": setting, "product_group": group, "MAPE_mean": per_seed.mean(),
                        "MAPE_spread": per_seed.max() - per_seed.min(), "MAE_mean": mae.mean(), "seeds": len(per_seed)})
    return pd.DataFrame(out)


# ---------------------------------------------------------------- linear reference on the holdout year
def linear_reference_on_holdout(data, extra=()):
    """Card 10's model (one log-linear regression per group: weekday, month, events, trend held at the last fit
    day), refit on the step-a rows and evaluated on the holdout year. Copied, not imported (card rules).
    Costs no network runs; lets us judge the network on the holdout year without touching the validation year.
    extra: more input columns (e.g. WEATHER), as in card 03."""
    train = data[data["set"] == "train"]
    fit = with_held_trend(train[train["Datum"] <= ES_FIT_END], ES_FIT_END, data)
    hold = with_held_trend(train[train["Datum"].between(*HOLDOUT)], ES_FIT_END, data)

    def design(rows):
        wd = pd.get_dummies(rows["weekday_num"].astype(int), prefix="wd").reindex(columns=[f"wd_{i}" for i in range(1, 7)], fill_value=0)
        m = pd.get_dummies(rows["month"].astype(int), prefix="m").reindex(columns=[f"m_{i}" for i in range(2, 13)], fill_value=0)
        x = pd.concat([wd, m, rows[EVENTS + ["trend_frozen"] + list(extra)]], axis=1).astype(float)
        x.insert(0, "const", 1.0)
        return x

    out = pd.Series(np.nan, index=hold.index)
    for group, f in fit.groupby("Warengruppe"):
        xf = design(f)
        keep = xf.columns[(xf != 0).any()]
        beta, *_ = np.linalg.lstsq(xf[keep].to_numpy(), np.log(f["Umsatz"].to_numpy()), rcond=None)
        h = hold[hold["Warengruppe"] == group]
        out[h.index] = np.exp(design(h)[keep].to_numpy() @ beta)
    return hold.assign(pred=out)
