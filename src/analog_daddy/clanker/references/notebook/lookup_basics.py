# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "analog-daddy==3.0.1a4",
#     "marimo>=0.26.1",
#     "numpy==2.5.5",
#     "polars==2.2.0",
#     "pyarrow==26.0.1",
#     "quantiphy==2.23",
#     "wigglystuff==0.6.3",
#     "xarray==2026.12.0",
# ]
# [tool.marimo.display]
# theme = "dark"
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    from pathlib import Path
    import xarray as xr
    from quantiphy import as_real

    return as_real, mo, xr


@app.cell
def _(as_real, mo):
    _filetypes = [".nc", ".hdf5"]
    _max_size = "100 MB"

    uploads = mo.ui.file(
        filetypes=_filetypes,
        multiple=False,
        kind="area",
        max_size=int(as_real(_max_size)),
        label=f"""
        Upload your lookup tables here.
        - Accepted types: {_filetypes}
        - Max Size: {_max_size}
        """
    )
    uploads
    return (uploads,)


@app.cell(expand_output=True)
def netcdf_open(mo, uploads, xr):
    mo.stop(not uploads.value, mo.callout("Upload the Lookup table first.",kind="warn"))
    reopened_grouped_tree = xr.open_datatree(
        uploads.value[0].contents, engine="netcdf4"
    )
    reopened_grouped_tree


if __name__ == "__main__":
    app.run()
