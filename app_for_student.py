from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from shiny import App, Inputs, Outputs, Session, render, reactive, ui

DATA_PATH = Path(__file__).parent / "data" / "us_macro_quarterly.csv"

VARIABLE_LABELS = {
    "realgdp": "Real GDP",
    "realcons": "Real Consumption",
    "realinv": "Real Investment",
    "cpi": "Consumer Price Index",
    "unemp": "Unemployment Rate",
    "infl": "Inflation Rate",
    "tbilrate": "Treasury Bill Rate",
    "realint": "Real Interest Rate",
    "m1": "Money Supply (M1)",
    "pop": "Population",
}


# ---------- Data helpers ----------
def load_data() -> pd.DataFrame:
    """Load the included quarterly macroeconomic dataset."""
    df = pd.read_csv(DATA_PATH, parse_dates=["date"])
    return df


def normalize_to_100(series: pd.Series) -> pd.Series:
    """Convert a series into an index where the first valid value equals 100."""
    clean = series.dropna()
    if clean.empty or clean.iloc[0] == 0:
        return series * np.nan
    return series / clean.iloc[0] * 100


# TODO FOR STUDENTS:
# Add more helper functions here, for example:
# - compute year-over-year growth
# - create recession-period flags from visual inspection
# - create a rolling volatility measure
# - create an economic stress indicator from inflation and unemployment


app_ui = ui.page_sidebar(
    ui.sidebar(
        ui.h3("Dashboard Controls"),
        ui.input_slider(
            "year_range",
            "Year range",
            min=1959,
            max=2009,
            value=(1959, 2009),
            step=1,
            sep="",
        ),
        ui.input_select("target", "Main variable", choices=VARIABLE_LABELS, selected="realgdp"),
        ui.input_select("compare", "Compare with", choices=VARIABLE_LABELS, selected="unemp"),
        ui.input_slider("rolling_window", "Rolling window (quarters)", min=2, max=16, value=4, step=1),
        ui.input_slider("forecast_horizon", "Forecast horizon (quarters)", min=2, max=12, value=8, step=1),
        ui.hr(),
        ui.markdown(
            """
            **Student mission**

            Start from this working template. Then improve it by adding better EDA, clearer visual stories, and a simple forecasting section.
            """
        ),
    ),
    ui.h1("US Macroeconomic Time-Series Dashboard"),
    ui.markdown(
        """
        This starter dashboard uses quarterly US macroeconomic data from 1959Q1 to 2009Q3.
        Use it to explore historical patterns first, then make a simple forecast.
        """
    ),
    ui.navset_tab(
        ui.nav_panel(
            "1. Data overview",
            ui.h3("Dataset snapshot"),
            ui.output_table("summary_table"),
            ui.h3("First rows"),
            ui.output_table("preview_table"),
        ),
        ui.nav_panel(
            "2. Historical pattern",
            ui.h3("Main time-series"),
            ui.output_plot("main_ts_plot"),
            ui.markdown(
                """
                **TODO:** Add annotations. For example, mark periods where unemployment rose sharply or inflation spiked.
                """
            ),
        ),
        ui.nav_panel(
            "3. Compare variables",
            ui.h3("Normalized comparison"),
            ui.output_plot("comparison_plot"),
            ui.markdown(
                """
                **TODO:** Improve this view. Ideas: add correlation, make the normalization optional, or compare growth rates instead of levels.
                """
            ),
        ),
        ui.nav_panel(
            "4. Student extension zone",
            ui.h3("Your visualization here"),
            ui.output_plot("student_plot"),
            ui.markdown(
                """
                **TODO:** Replace this placeholder with your own visualization.

                Suggested ideas:
                - Scatter plot: unemployment vs inflation
                - Heatmap: correlation among selected variables
                - Boxplot: GDP growth by quarter
                - Bar chart: number of high-inflation quarters by decade
                """
            ),
        ),
        ui.nav_panel(
            "5. Simple forecast",
            ui.h3("Naive forecast template"),
            ui.output_plot("forecast_plot"),
            ui.markdown(
                """
                **TODO:** This currently uses a very simple last-value forecast. Improve it with a rolling mean, linear trend, or seasonal adjustment.
                """
            ),
        ),
    ),
)


def server(input: Inputs, output: Outputs, session: Session):
    @reactive.Calc
    def data_filtered() -> pd.DataFrame:
        df = load_data()
        start_year, end_year = input.year_range()
        return df[(df["year"] >= start_year) & (df["year"] <= end_year)].copy()

    @output
    @render.table
    def summary_table():
        df = data_filtered()
        target = input.target()
        return pd.DataFrame(
            {
                "Metric": [
                    "Rows",
                    "Start period",
                    "End period",
                    "Selected variable",
                    "Missing values in selected variable",
                    "Mean of selected variable",
                ],
                "Value": [
                    len(df),
                    df["period"].iloc[0],
                    df["period"].iloc[-1],
                    VARIABLE_LABELS[target],
                    int(df[target].isna().sum()),
                    round(float(df[target].mean()), 2),
                ],
            }
        )

    @output
    @render.table
    def preview_table():
        return data_filtered().head(8)

    @output
    @render.plot
    def main_ts_plot():
        df = data_filtered()
        target = input.target()
        window = input.rolling_window()

        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(df["date"], df[target], label="Actual")

        # Starter feature: rolling mean. Students can improve this with better smoothing.
        df["rolling"] = df[target].rolling(window=window, min_periods=1).mean()
        ax.plot(df["date"], df["rolling"], label=f"{window}-quarter rolling mean")

        ax.set_title(f"Historical pattern of {VARIABLE_LABELS[target]}")
        ax.set_xlabel("Date")
        ax.set_ylabel(VARIABLE_LABELS[target])
        ax.legend()
        ax.grid(alpha=0.3)
        fig.tight_layout()
        return fig

    @output
    @render.plot
    def comparison_plot():
        df = data_filtered()
        target = input.target()
        compare = input.compare()

        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(df["date"], normalize_to_100(df[target]), label=VARIABLE_LABELS[target])
        ax.plot(df["date"], normalize_to_100(df[compare]), label=VARIABLE_LABELS[compare])
        ax.set_title("Normalized comparison: first visible quarter = 100")
        ax.set_xlabel("Date")
        ax.set_ylabel("Index value")
        ax.legend()
        ax.grid(alpha=0.3)
        fig.tight_layout()
        return fig

    @output
    @render.plot
    def student_plot():
        # This is intentionally simple. Students should replace it with their own EDA chart.
        df = data_filtered()
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.scatter(df["unemp"], df["infl"], alpha=0.7)
        ax.set_title("Starter scatter plot: unemployment vs inflation")
        ax.set_xlabel("Unemployment rate")
        ax.set_ylabel("Inflation rate")
        ax.grid(alpha=0.3)
        fig.tight_layout()
        return fig

    @output
    @render.plot
    def forecast_plot():
        df = data_filtered()
        target = input.target()
        horizon = input.forecast_horizon()

        history = df[["date", "period", target]].dropna().copy()
        last_value = history[target].iloc[-1]
        last_date = history["date"].iloc[-1]
        future_dates = pd.date_range(last_date + pd.offsets.QuarterEnd(), periods=horizon, freq="QE")
        forecast_values = np.repeat(last_value, horizon)

        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(history["date"], history[target], label="Historical data")
        ax.plot(future_dates, forecast_values, linestyle="--", marker="o", label="Naive forecast")
        ax.set_title(f"Simple forecast template for {VARIABLE_LABELS[target]}")
        ax.set_xlabel("Date")
        ax.set_ylabel(VARIABLE_LABELS[target])
        ax.legend()
        ax.grid(alpha=0.3)
        fig.tight_layout()
        return fig


app = App(app_ui, server)
