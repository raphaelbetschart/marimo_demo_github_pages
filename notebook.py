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
def _(mo):
    mo.md(r"""
    ## Select beer styles
    """)
    return


@app.cell
def _(df, mo):
    multiselect = mo.ui.multiselect.from_series(df["style"])
    multiselect
    return (multiselect,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Selected beer styles are stored in multiselect.value
    """)
    return


@app.cell
def _(df, multiselect):
    styles = df.filter(df["style"].is_in(multiselect.value))
    return (styles,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Plot the IBU per beer style
    """)
    return


@app.cell
def _(alt, styles):
    alt.Chart(styles).mark_boxplot(extent='min-max').encode(
        x="style",
        y="ibu"
    )
    return


if __name__ == "__main__":
    app.run()
