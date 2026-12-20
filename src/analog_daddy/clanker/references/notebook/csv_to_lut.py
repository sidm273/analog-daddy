# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "analog-daddy==3.0.1a4",
#     "marimo>=0.26.1",
#     "polars==2.2.0",
#     "pyarrow==26.0.1",
#     "pydantic==2.14.4",
#     "wigglystuff==0.6.3",
#     "xarray==2026.12.0",
# ]
# [tool.marimo.display]
# theme = "dark"
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full", app_title="CSV to LUT Import")

with app.setup:
    import marimo as mo


@app.cell(hide_code=True)
def _(url):
    mo.md(rf"""
    # CSV to LUT

    This notebook demos turning your simulation results (exported as a CSV) to a xarray dataset to be saved as NetCDF.

    Briefly, these are the steps we take.

    1. Import the CSV and tidy it into a polars dataframe.
    2. Group the tidy dataframe by device groups.
    3. Convert each group to an xarray `Dataset` indexed by the sweep variables.
    4. Pack the groups into an xarray `DataTree` and export it as NetCDF.

    For demo, a minimal GPDK45 sweep data is loaded from a github gist.

    {url}

    Its info is as follows.

    | Variable name | Number of independent sweeps |
    |--|--|
    | ds | 4 |
    | gs | 4 |
    | length | 3 |
    | sb | 3|
    """)


@app.cell
def imports_url():
    from urllib.request import urlopen
    from urllib.error import HTTPError
    import polars as pl
    from pydantic import Field
    from xarray import Dataset, DataTree
    from wigglystuff import ApiDoc

    from analog_daddy import DefaultConfig
    from analog_daddy.csv_io import UnfuckCSV
    from analog_daddy.mootils import mo_table
    from analog_daddy.plutils import scan_nested_params
    from analog_daddy.units import Length, Temperature, Voltage, Width

    default_url = "https://gist.githubusercontent.com/sidm273/d90f2338107821dab2e17e41f80d8527/raw/84ffe1e0e23fd13cdd68a9118eaae430e3ae0f1b/mini_GPDK45.csv"
    url = mo.ui.text(
        value=default_url,
        placeholder="Enter url for custom csv",
        kind="url",
        label="Custom remote CSV URL",
        full_width=True,
    )
    return (
        ApiDoc,
        DataTree,
        Dataset,
        DefaultConfig,
        Field,
        HTTPError,
        Length,
        Temperature,
        UnfuckCSV,
        Voltage,
        Width,
        mo_table,
        pl,
        scan_nested_params,
        url,
        urlopen,
    )


@app.cell
def fetch_csv(HTTPError, pl, scan_nested_params, url, urlopen):
    try:
        with urlopen(url.value, timeout=30) as response:
            contents = response.read()
            raw_df = pl.read_csv(contents)
            mo.output.append(
                mo.callout(
                    value="Loaded the remote CSV successfully.",
                    kind="success",
                    title="Go ahead!",
                )
            )
    except (
        HTTPError,
        ValueError,
    ):
        mo.stop(
            True,
            output=mo.callout(
                value="Check the entered url, or use the default url.",
                kind="danger",
                title="Hold the fuck up!",
            ),
        )
    indep_vars = scan_nested_params(raw_df, scan_col="Point")
    return contents, indep_vars, raw_df


@app.cell(hide_code=True)
def _(indep_vars: list[str], raw_df):
    mo.md(f"""
    The CSV can be directly read into a dataframe. But it is untidy, and not ready for xarray.

    Independent Variables found: {indep_vars}

    {mo.as_html(raw_df)}
    """)


@app.cell(expand_output=True)
def tidy_df(UnfuckCSV, contents, mo_table):
    dataset = (
        UnfuckCSV(name="mini GPDK45", contents=contents)
        .classify()
        .read_csv()
        .tidy_df()
    )
    df = dataset.df
    mo.output.append(
        mo.md("""
    ## Import flow

    Refer the [`UnfuckCSV` docs][ad_unfuck_csv_docs] for more info.

    [ad_unfuck_csv_docs]: https://sid555.com/analog-daddy/api/analog_daddy/csv_io/#analog_daddy.csv_io.UnfuckCSV

    ### Tidied dataframe
    """)
    )
    mo.output.append(mo_table(df))
    return (df,)


@app.cell(expand_output=True)
def _(df):
    mo.output.append(mo.md("## Per-group data processing."))
    for group, data in df.group_by("group_name"):
        mo.output.append(
            mo.md(f"""
        - **Group**: {group[0]}
        - **Data Shape**: {data.shape}
        """)
        )


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Dataframe ⟶ Dataset ⟶ Datatree flow
    """)


@app.cell(expand_output=True)
def conf(ApiDoc, DefaultConfig, Field, Length, Temperature, Voltage, Width):
    mo.output.append(
        mo.md("""
    This would be the place where you add additional metadata to be saved alongside your LUT. You can do so by editing the `LUTMetadata` class.
    """)
    )

    # TODO: See if there is a marimo ui/batch/form way to get data and pydantic models linked. not just for validation but the UI is generated based on basic pydantic types.
    # Maybe json schema can be used.
    class LUTMetadata(DefaultConfig):
        """
        Metadata to be saved alongside the LUT.
        """

        info: str = Field(
            default="GPDK 45 nm",
            description="PDK name",
        )
        temperature: Temperature = Field(
            default=Temperature(27),
            description="Simulation temperature",
        )
        corner: str = Field(
            default="tt", description="Process corner, e.g. tt, ss, ff"
        )
        width: Width = Field(
            default=Width("32 um"),
            description="Transistor width used in the testbench",
        )
    # HACK: to display pydantic models without too much noise.
    _api_doc = ApiDoc(LUTMetadata)
    _api_doc.doc = {
        **_api_doc.doc,
        "signature": "",
        "methods": [],
        "properties": [],
    }

    mo.output.append(mo.ui.anywidget(_api_doc))

    conf = LUTMetadata(
        vdd=Voltage("900 mV"),
        is_finfet=False,
        min_length=Length("45 nm"),
        max_length=Length("10 um"),
        length_increment=Length("10 nm"),
        min_width=Width("90 nm"),
        max_width=Width("1000 um"),
        voltage_step=Voltage("20 mV"),
    )
    mo.output.append(mo.md("The `conf` to be stored along with the dataset."))
    mo.output.append(
        mo.json(
            conf.model_dump(context={"quantity_format": "str"}),
        )
    )
    return (conf,)


@app.cell(expand_output=True)
def build_datatree(DataTree, conf, df, indep_vars: list[str]):
    tree: DataTree = DataTree.from_dict(
        {
            group_element: group_data.drop("group_name")
            .to_pandas()
            .set_index(indep_vars)
            .to_xarray()
            .rename({"ds": "vds", "gs": "vgs", "sb": "vsb"})
            for (group_element,), group_data in df.group_by(
                "group_name", maintain_order=True
            )
        }
    )
    tree.attrs.update(conf.model_dump(context={"quantity_format": "str"}))
    tree
    return (tree,)


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    You can also assign the data tree's node to a variable for easy access.
    """)


@app.cell
def view_device(Dataset, tree: "DataTree"):
    nmos_svt: Dataset = tree.nmos_svt.dataset
    nmos_svt


@app.cell(hide_code=True)
def _():
    mo.md(r"""
    ## Saving the LUT

    Here we prefer using the `netcdf4` format to save the data since that is the closest representation of xarray's memory view. If you are unsure, just use `netcdf4`.

    There are a host of other formats that you can save to. For all supported formats refer [xarray's Reading and writing files](https://docs.xarray.dev/en/stable/user-guide/io.html)
    """)


@app.cell
def download_netcdf(tree: "DataTree"):
    _down_btn = mo.download(
        data=lambda: bytes(tree.to_netcdf(engine="netcdf4")),
        filename="lookup.nc",
        mimetype="application/x-netcdf",
        label="Download NetCDF",
    )
    _down_btn


if __name__ == "__main__":
    app.run()
