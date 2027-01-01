# Project constitution

This file tells coding agents (Claude Code, Codex, Cursor, …) what this project is about and which rules apply. It is read at the start of every agent session. The course infrastructure below is filled in. Your team adds the rest in week 3: `/setup-ds-project` adds a section that points to your canvas, glossary and decision log, and `/grill-question` fills the canvas.

## Team

Team name: **HASH**

- Hanif Ahmed Sakhi
- Afifa Khalid
- Huie Feng
- Saikiran Panchireddi

[Who is responsible for what, e.g. data preparation, baseline model, neural network, presentation: still to be decided by the team.]

## Data

- Sales, weather and Kiel Week data: see the [dataset documentation](https://github.com/opencampus-sh/intro-to-data-science-and-ml/blob/main/data/bakery/README.md). Load the files from `https://raw.githubusercontent.com/opencampus-sh/intro-to-data-science-and-ml/main/data/bakery/`.
- Additional data sources:
  - Public holidays for Schleswig-Holstein: Python package [`holidays`](https://pypi.org/project/holidays/) (installed with uv). Variables: `is_holiday`, `day_before_holiday`.
  - School holidays Schleswig-Holstein: openholidaysapi.org (Saikiran, D8). Variable: `school_holiday`.
  - Calendar-only features: `is_weekend` (Huie, D9), `start_of_month` (Hanif, D10), `trend` with `trend_frozen_valid` / `trend_frozen_kaggle` (Huie, D13): `0_DataPreparation/huie-trend-feature.csv`.
  - CAU lecture periods (Hanif, D11): `0_DataPreparation/hanif-university-lecture-dates.csv` (source and confidence per semester). Variable: `uni_lectures`.
- Kaggle competition (course competition, Week 4): **[Bakery Sales Prediction Winter 2026/27](https://www.kaggle.com/competitions/bakery-sales-prediction-winter-2026-27)**. Team name on Kaggle: **Team 2** (EduHub team number). Not last year's `winter-2025-26` competition. Its `test.csv` is identical to this year's, checked on 2026-12-08, but scores there do not count.
  - **Test period:** 2018-08-01 to 2019-07-30. Kaggle's `test.csv` (columns `id`, `Datum`, `Warengruppe`) has **1,830 rows**: no rows on 10 days (31 Oct, 25/26 Dec 2018, 1 Jan, 20 Mar, 3 Apr, 19 Apr, 1 May, 10 Jul and 31 Jul 2019), and seasonal bread only from 2018-11-01 to 2018-12-28. Turnover is withheld. Our prepared test year (D6) has 1,948 rows, a superset, so uploads are filtered to Kaggle's ids (D12).
  - **Kaggle test file:** keep it at `data_private/kaggle_test.csv`, which Git ignores (the 2026/27 file is byte-identical to the 2025/26 one). Never commit it, or an upload file built from it (`*_kaggle.csv`).
  - **Metric:** MAPE (mean absolute percentage error) averaged over **all test rows** (Evaluation page: 100 %/n times the sum over all n observations), shown by Kaggle as a fraction (0.195 = 19.5 %), with a public and a private score on different parts of the test rows. Our validation MAPE "all groups" is computed the same way.
  - **Submission format:** CSV with one row per test `id`; the `id` is `YYMMDD` + product group (e.g. `1808011` = 2018-08-01, Bread). Header `id,umsatz` (lowercase, as on the Evaluation page), one row per id of `test.csv`. Our upload files use exactly that header. The ids are the 7-digit ones in `test.csv` (the page's example shows 9 digits, but `test.csv` is what counts); a card 01 upload with these ids was scored on 2026-12-01.
  - **Product groups:** 1 Bread, 2 Rolls, 3 Croissants, 4 Confectionery, 5 Cakes, 6 Seasonal bread (only sold Oct–Jan).
  - **Why a full year:** the forecast must work in every season, including Kiel Week, Christmas and the seasonal bread season. No sales from the test year are known, so features that use recent sales (lags, moving averages ending yesterday) cannot be used for the submission; only calendar, events and weather (and sales up to 2018-07-31) can.
  - The Kaggle test file stays out of this public repository unless the competition rules allow it.

## Conventions

- Environment: managed with **uv**. Install with `uv sync`; add packages only with `uv add <package>` (never `pip install`), and commit `pyproject.toml` and `uv.lock`.
- Work in Jupyter notebooks in the folder of the respective project step (`0_DataPreparation`, `1_DatasetCharacteristics`, `2_BaselineModel`, `3_Model`). Notebooks must run from top to bottom without errors.
- Every notebook starts with a short markdown cell explaining its purpose; important steps are explained in plain language.
- Weekdays are ordered Monday to Sunday, never alphabetically.
- [Further team conventions, e.g. naming of files and variables]

## How the agent should work

- Explain what you do in plain language and name the concept behind it. Many team members are not programmers.
- State your plan before you change code, and point out what we should check in the results.
- Never invent results: run the code and report what it actually returns.
- Questions about the decision, the audiences, what counts as success, what is known in advance, how to split the data and which checks to run are the team’s to decide. If the canvas or the decision log does not settle them yet, ask; do not decide them yourself.
- Only work inside this repository. Ask before deleting files, installing software outside the project environment or pushing to GitHub.
- Never write passwords, API keys or personal data into files.

## Agentic data science

- Canvas: `CANVAS.md` (read before any analysis work; update when something is decided)
- Glossary: `GLOSSARY.md`; decisions: `DECISIONS.md`
- Checks: `checks/`, run with `uv run pytest checks/`; experiment log: `experiments/LOG.md`
- Tracker: local files under `issues/` (analysis plans and experiment cards as Markdown files)
- Data: `https://raw.githubusercontent.com/opencampus-sh/intro-to-data-science-and-ml/main/data/bakery/` (sales `umsatzdaten_gekuerzt.csv`, weather, Kiel Week). Raw data is read-only.
