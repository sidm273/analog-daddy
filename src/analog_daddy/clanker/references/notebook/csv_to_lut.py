# /// script
# dependencies = [
#     "analog-daddy==3.0.1a3",
#     "marimo>=0.26.1",
#     "polars==2.2.0",
#     "pyarrow==26.0.1",
#     "wigglystuff==0.6.3",
#     "xarray==2026.12.0",
# ]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full", app_title="CSV to LUT Import")

with app.setup:
    import marimo as mo


@app.cell
def _():
    from urllib.request import urlopen

    import polars as pl
    from pathlib import Path
    from xarray import Dataset, DataTree

    from analog_daddy.csv_io import UnfuckCSV
    from analog_daddy.plutils import scan_nested_params

    _dataset_url = "https://gist.githubusercontent.com/sidm273/d90f2338107821dab2e17e41f80d8527/raw/84ffe1e0e23fd13cdd68a9118eaae430e3ae0f1b/mini_GPDK45.csv"

    with urlopen(_dataset_url, timeout=30) as response:
        contents = response.read()
    return DataTree, Dataset, Path, UnfuckCSV, contents, pl, scan_nested_params


@app.cell
def _(contents, pl, scan_nested_params):
    raw_df = pl.read_csv(contents)
    indep_vars = scan_nested_params(raw_df, scan_col="Point")
    return indep_vars, raw_df


@app.cell(hide_code=True)
def _(indep_vars: list[str], raw_df):
    mo.md(f"""
    The CSV can be directly read into a dataframe. But it is untidy, and not ready for xarray.

    Independent Variables found: {indep_vars}

    {mo.as_html(raw_df)}
    """)


@app.cell(expand_output=True)
def _(UnfuckCSV, contents):
    from analog_daddy.mootils import mo_table

    dataset = (
        UnfuckCSV(name="mini GPDK45", contents=contents)
        .classify()
        .read_csv()
        .tidy_df()
    )
    df = dataset.df
    mo.output.append(mo.md("## Here's a tidy version"))
    mo.output.append(mo_table(df))
    return (df,)


@app.cell(expand_output=True)
def _(df):
    mo.output.append(mo.md("Now we process the data per group"))
    for group, data in df.group_by("group_name"):
        mo.output.append(mo.md(f"""
        - **Group**: {group[0]}
        - **Data Shape**: {data.shape}
        """))


@app.cell(expand_output=True)
def _(DataTree, df, indep_vars: list[str]):
    tree: DataTree = DataTree.from_dict(
        {
            group_element: group_data.drop("group_name")
            .to_pandas()
            .set_index(indep_vars)
            .to_xarray()
            for (group_element,), group_data in df.group_by("group_name", maintain_order=True)
        }
    )
    tree
    return (tree,)


@app.cell
def _(Dataset, tree: "DataTree"):
    nmos_svt: Dataset = tree.nmos_svt.dataset
    nmos_svt


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Saving the LUT

    Here we prefer using the `netcdf4` format to save the data since that is the closest representation of xarray's memory view.
    """)


@app.cell
def _():
    save = mo.ui.run_button(kind="success",label="Click to Save")
    save
    return (save,)


@app.cell
def _(Path, save, tree: "DataTree"):
    mo.stop(not save.value)
    nc_path = Path(".") / "lookup.nc"
    tree.to_netcdf(nc_path, engine="netcdf4")
    mo.callout(f"File Saved at {nc_path}",
              kind="success"
              )


if __name__ == "__main__":
    app.run()
