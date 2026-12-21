# Bakery Sales Forecast

We forecast the daily turnover of six product groups of a bakery in Kiel using machine learning techniques. Weather, holidays and Kiel Week are included as factors that influence sales. This project is part of the opencampus.sh course "Intro to Data Science and ML".

## Description

This project focuses on sales forecasting for a bakery branch, utilizing historical sales data spanning from July 1, 2013, to July 31, 2018, to inform inventory and staffing decisions. We aim to predict future sales for six specific product categories: Bread, Rolls, Croissants, Confectionery, Cakes, and Seasonal Bread. Our methodology integrates statistical and machine learning techniques, beginning with a baseline linear regression model to identify fundamental trends, and progressing to a sophisticated neural network designed to discern more nuanced patterns and enhance forecast precision. The initiative encompasses data preparation, crafting bar charts with confidence intervals for visualization, and fine-tuning models to assess their performance on test data from August 1, 2018, to July 31, 2019, using the Mean Absolute Percentage Error (MAPE) metric for each product category.

### Task Type

Regression

### Results Summary

-   **Best Model:** [Name of the best-performing model]
-   **Evaluation Metric:** MAPE
-   **Result by Category** (Identifier):
    -   **Bread** (1): [XX]%
    -   **Rolls** (2): [XX]%
    -   **Croissant** (3): [XX]%
    -   **Confectionery** (4): [XX]%
    -   **Cake** (5): [XX]%
    -   **Seasonal Bread** (6): [XX]%

## Documentation

1.  [**Data Import and Preparation**](0_DataPreparation/)
2.  [**Dataset Characteristics (Barcharts)**](1_DatasetCharacteristics/)
3.  [**Baseline Model**](2_BaselineModel/)
4.  [**Model Definition and Evaluation**](3_Model/)
5.  [**Presentation**](4_Presentation/README.md)

## For the operations manager

*Draft by Hanif (2026-12-21), for the team to agree in the decision call. Week 6 asks for three sentences, Week 7 for one paragraph on the error measure.*

**What drives sales:** the weekday matters most (on Sundays bread sells about half as much as on a Monday, while rolls and confectionery sell more), followed by the season (rolls and croissants peak in summer) and a few special days (New Year's Eve brings about eight times the usual cakes, and Kiel Week about a fifth more rolls and croissants). **How much better than "the usual":** our best model is off by about 18 % on a typical day, against 22 % for "the usual for this weekday and month", so roughly a fifth fewer errors. **What the data cannot tell us:** why sales fell in 2015/16, what was baked or thrown away (we only see what was sold), and whether the sales level will keep falling.

| Forecast | Validation MAPE 2017/18 | Kaggle public |
|---|---|---|
| Card 01: "the usual" (average per product group, weekday and month) | 22.0 % | 19.5 % |
| Card 02: linear model (weekday, month, holidays, Kiel Week) | 19.6 % | 19.0 % |
| Card 04 (Saikiran): card 02 + school holidays | 19.6 % | **18.0 %** |
| Card 10: card 02 + frozen trend | 17.9 % | not submitted |
| Card 11: the team's first final model (card 10 + weather + school holidays) | 17.6 % | about 20 % |
| **Card 12: card 11 without the trend, at last year's level** | **17.6 %** | 18.6 % |

**Too little bread, and how to fix it:** our forecasts aim at a typical day, so each fresh product comes out too low on about half of the days, and bread sales are rising again. For the bakery we suggest baking the forecast **plus a small margin** for bread, rolls and croissants (card 13). If running out costs twice as much as leftovers, that is about +6 % for bread and +10 % for croissants. In two of three test years it cut the cost by about 8 %, mostly for bread and croissants; in a year when sales fell, it cost more, and that only shows afterwards. The Kaggle file stays without the margin.

**Which error measure we use, and why:** we compare forecasts mainly by MAPE, the average percentage error. Kaggle scores with it, and it treats small and large products fairly. Next to it we report the error in euros (MAE), and for bread, rolls and croissants we check in which direction a forecast misses. A morning without rolls loses sales and customers, while leftover bread loses only its baking cost, so a forecast that is often too low is worse than its MAPE suggests. This matters for our two best models: card 10 has the lowest MAPE, but it bakes too little bread, rolls and croissants on 64 % of days (card 02: 41 %). If a euro of missed sales costs the bakery more than about 1.2 times a euro of leftovers, card 02 is the cheaper forecast for these products. *The cost ratio is an assumption for the team and the bakery to agree on.* Details: `3_Model/hanif-error-measures.ipynb`.

## Split and checks

We forecast a full year ahead without knowing any recent sales, so the data is split **by time, never at random**: the model learns from 1 July 2013 to 31 July 2017 and is evaluated on the following year, 1 August 2017 to 31 July 2018. That validation year has the same length and season as the Kaggle test year (August 2018 to July 2019), so its score is a fair preview of the Kaggle score. A random split would let the model see days from the same weeks it is tested on and would make it look better than it is. All model choices use the validation year only; the test year is predicted once, after the final model is chosen, by refitting on all training data. Automated checks (`uv run pytest checks/`) confirm that the validation set is exactly that year, that every validation row and every test id gets exactly one prediction, that predictions can be recomputed from training rows alone (no leakage), and that the reported MAPE matches a recalculation from the saved predictions.

## Data

The sales, weather and Kiel Week data are documented in the [course resources repository](https://github.com/opencampus-sh/intro-to-data-science-and-ml/blob/main/data/bakery/README.md). Load them directly from there, e.g.:

```python
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/opencampus-sh/intro-to-data-science-and-ml/main/data/bakery/"
sales = pd.read_csv(BASE_URL + "umsatzdaten_gekuerzt.csv")
```

[List here any additional data sources you use and the variables you created from them.]

## Setup

This repository uses [uv](https://docs.astral.sh/uv/). To reproduce the results, clone the repository and run `uv sync`; then select the Python interpreter from `.venv` as kernel for the notebooks. Add packages with `uv add <package>` so that `pyproject.toml` and `uv.lock` stay up to date for the whole team.

### Agent skills

The project uses the [agentic data science skills](https://github.com/steffen74/agentic-data-science) (`/setup-ds-project`, `/grill-question`, `/explore-data`, …).

- **Claude Code (CLI or VS Code extension):** nothing to install. When you open this folder for the first time, Claude Code asks whether you trust it: answer **yes**. The repository’s `.claude/settings.json` then loads the skills as a plugin and keeps them up to date with each new release. If the skills do not show up, check that VS Code is not in Restricted Mode and restart Claude Code.
- **GitHub Copilot, Codex, Cursor or another agent:** install the skills into this repository once with `npx skills@latest add steffen74/agentic-data-science` (needs [Node.js](https://nodejs.org/) 22.20 or newer) and commit them, so the whole team has them. If the installer asks which agents to install for, leave out Claude Code: it already gets the skills from the plugin. This makes a copy: run the command again when a new version is announced in the course room.


## Cover Image

[Replace `CoverImage/cover_image.png` with an image that represents your project.]

![Cover image](CoverImage/cover_image.png)
