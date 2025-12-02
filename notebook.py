# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "altair==6.0.0",
#     "polars==1.35.2",
# ]
# ///

import marimo

__generated_with = "0.18.1"
app = marimo.App(width="medium")


@app.cell
def _(mo):
    mo.md(r"""
    # Interactive Marimo Notebook
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    This webpage is able to run Python code directly in your browser via Pyodide. To show the code used to generate this, click on the three dots on the right side a click on `Show Code`
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Import packages
    """)
    return


@app.cell
def _():
    import polars as pl
    import altair as alt
    import marimo as mo
    return alt, mo, pl


@app.cell
def _(mo):
    mo.md(r"""
    ## Read online dataset
    """)
    return


@app.cell
def _(pl):
    df = pl.read_csv("https://raw.githubusercontent.com/nickhould/craft-beers-dataset/refs/heads/master/data/processed/beers.csv")
    return (df,)


@app.cell
def _(df):
    df
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Select beer styles
    """)
    return


@app.cell
def _(df, mo):
    multiselect = mo.ui.multiselect.from_series(df["style"], label = "")
    mo.md(f"Choose a beer style: {multiselect}")
    return (multiselect,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Selected beer styles are stored in multiselect.value
    """)
    return


@app.cell
def _(df, multiselect):
    filtered = df.filter(df["style"].is_in(multiselect.value))
    return (filtered,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Plot the IBU per beer style
    """)
    return


@app.cell
def _(alt, filtered):
    alt.Chart(filtered).mark_boxplot(size = 50).encode(
        x = alt.X("style", axis=alt.Axis(title = "Style")),
        y = alt.Y("ibu", axis=alt.Axis(title = "International Bitterness Units (IBU)"))
    ).configure_axis(
        labelFontSize = 15,
        labelAngle = 45,
        titleFontSize = 20
    )
    return


if __name__ == "__main__":
    app.run()
