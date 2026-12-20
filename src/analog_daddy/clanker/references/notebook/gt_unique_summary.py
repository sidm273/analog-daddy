# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "analog-daddy==3.0.1a4",
#     "great-tables==1.3.0",
#     "marimo>=0.26.1",
#     "polars==2.2.0",
# ]
# [tool.marimo.display]
# theme = "dark"
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full", app_title="Simple summary using great tables.")

with app.setup:
    import marimo as mo


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    # Unique value rendering with Great Tables

    This notebook demos collapsing repeated values into a compact, readable
    summary per group in a Great Table. We collapse aggregate lists to unique values and render them compactly
       via the `analog_daddy.plexpr` helpers (`list_cast`, `list_render_unique`).
    """)


@app.cell
def _():
    import polars as pl
    import polars.selectors as cs
    from great_tables import GT
    from great_tables.data import gtcars as dataset

    from analog_daddy.plexpr import list_cast, list_render_unique

    return GT, cs, dataset, list_cast, list_render_unique, pl


@app.cell
def _(dataset, pl):
    df = pl.from_pandas(dataset)
    df
    return (df,)


@app.cell
def _(GT, cs, df, list_cast, list_render_unique, pl):
    GT(
        df.select("mfr", "model", "bdy_style", "drivetrain", "ctry_origin")
        .group_by(pl.col("ctry_origin"))
        .agg(
            cs.numeric(),
            cs.string(),
        )
        .with_columns(cs.list().list.unique())
        .with_columns(list_cast())
        .with_columns(list_render_unique())
    )


if __name__ == "__main__":
    app.run()
