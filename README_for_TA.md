# Python Shiny Lab: US Macroeconomic Time-Series Dashboard

## 1. Lab overview

This lab asks students to build a small interactive dashboard with **Python Shiny**. The dashboard should help users explore historical macroeconomic patterns first, then make a simple forecast.

The lab is designed for **30–45 minutes**. It is more open-ended than a simple line-chart exercise: students can choose variables, compare patterns, create their own EDA charts, and think about what the past suggests before forecasting the future.

## 2. Dataset introduction

This repo includes one ready-to-use CSV file:

```text
data/us_macro_quarterly.csv
```

The dataset contains **quarterly US macroeconomic data from 1959Q1 to 2009Q3**. It has **203 observations** and multiple economic variables, including:

| Column | Meaning |
|---|---|
| `date` | Quarter-end date |
| `period` | Quarter label, such as `1959Q1` |
| `realgdp` | Real gross domestic product |
| `realcons` | Real personal consumption expenditure |
| `realinv` | Real private domestic investment |
| `realgovt` | Real government spending and investment |
| `cpi` | Consumer Price Index |
| `m1` | Money supply measure |
| `tbilrate` | Treasury bill rate |
| `unemp` | Unemployment rate |
| `infl` | Inflation rate |
| `realint` | Real interest rate |
| `gdp_growth_pct` | Quarter-to-quarter GDP growth, created for this lab |
| `consumption_share_pct` | Consumption as a share of GDP |
| `investment_share_pct` | Investment as a share of GDP |
| `real_rate_gap` | Real interest rate minus inflation |

This dataset is useful because it contains several connected time-series. Students can ask questions such as:

- Does GDP grow smoothly over time?
- What happens to unemployment during weak economic periods?
- Do inflation and interest rates move together?
- Is investment more volatile than consumption?
- Which variables are easier or harder to forecast?

## 3. Project files

This simplified repo intentionally keeps the file structure small:

```text
shiny-us-macro-lab/
├── README.md
├── requirements.txt
├── app.py
├── solution_app.py
└── data/
    └── us_macro_quarterly.csv
```

### File roles

- `app.py`: starter dashboard template for students. It runs, but still has TODO sections.
- `solution_app.py`: example solution with more complete EDA and forecasting visualizations.
- `data/us_macro_quarterly.csv`: included dataset, so students do not need to download anything.
- `requirements.txt`: Python packages needed to run the dashboard.

## 4. Setup instructions

### Step 1: Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### Step 2: Install packages

```bash
pip install -r requirements.txt
```

### Step 3: Run the starter dashboard

```bash
python -m shiny run --reload --launch-browser app.py
```

If your terminal recognizes the `shiny` command directly, this also works:

```bash
shiny run --reload --launch-browser app.py
```

### Step 4: Run the example solution

```bash
python -m shiny run --reload --launch-browser solution_app.py
```

## 5. Lab task

Your goal is to improve the starter dashboard into a more insightful time-series dashboard.

The dashboard should follow this logic:

```text
EDA → historical pattern analysis → interpretation → simple forecast
```

Do **not** jump straight to forecasting. First, use the past to understand the data.

## 6. Suggested 30–45 minute flow

### Part A — Data understanding: 5–8 minutes

Open the dataset and answer:

- How many rows and columns are there?
- What is the time range?
- Which variables are levels, rates, or derived features?
- Are there missing values?

### Part B — Historical pattern EDA: 10–15 minutes

Create or improve visualizations such as:

- Line chart with rolling mean
- Normalized comparison between two variables
- Scatter plot between two economic indicators
- Correlation heatmap
- Boxplot by quarter
- Bar chart by decade

Example questions:

- Is investment more volatile than GDP?
- Does unemployment rise when GDP growth slows?
- Does inflation move together with the Treasury bill rate?
- Are some quarters systematically different from others?

### Part C — Insight writing: 5–7 minutes

Write 2–3 short insights inside the dashboard or in your notes.

A good insight should mention:

1. What pattern you observed.
2. Where in the chart or data it appears.
3. Why it might matter for forecasting.

Example:

> Real investment fluctuates more strongly than real consumption. This means investment may be harder to forecast with a simple trend model.

### Part D — Forecasting: 10–15 minutes

Start with a simple forecast, then improve it.

Possible methods:

- Last-value forecast
- Rolling-mean forecast
- Linear-trend forecast
- Linear trend with quarter adjustment

Forecasting questions:

- Is the forecast reasonable compared with recent history?
- Does the method work better for smooth variables like GDP than volatile variables like inflation?
- What could make the forecast misleading?

## 7. Student TODO ideas

In `app.py`, look for comments marked `TODO FOR STUDENTS` or `TODO`.

Possible extensions:

1. Add a correlation number below the comparison chart.
2. Add a scatter plot with a fitted trend line.
3. Add a heatmap of correlations among selected variables.
4. Add a recession/stress indicator based on high unemployment and high inflation.
5. Let users choose whether to show raw values, normalized values, or growth rates.
6. Replace the naive forecast with a rolling mean or linear trend forecast.
7. Add a short automatic interpretation text for the selected variable.

## 8. Expected output

By the end of the lab, students should have a dashboard that includes at least:

- One data overview table
- One historical time-series plot
- One comparison visualization
- One custom EDA visualization
- One simple forecast visualization
- A short explanation of what the past pattern suggests about the future

## 9. Submission suggestion

Students can submit:

1. Their edited `app.py` file.
2. A screenshot of their dashboard.
3. A short paragraph explaining their main insight and forecast assumption.

## 10. Fun challenge

Choose one variable and give your dashboard a mini-story title.

Examples:

- **GDP: The Slow Climber**
- **Inflation: The Drama Queen**
- **Investment: The Roller Coaster**
- **Unemployment: The Warning Signal**

Then make the visualizations support that story.
