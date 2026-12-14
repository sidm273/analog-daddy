#!/usr/bin/env --split-string=uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["cyclopts", "pydantic>=2", "rich"]
# ///
"""Export marimo notebooks and build the docs from the project root."""

import subprocess
from pathlib import Path

from cyclopts import App
from rich import print

app = App()


@app.default
def build_docs(
    *,
    src: Path = Path("src/analog_daddy/clanker/references/notebook"),
    dest: Path = Path("docs/notebook"),
) -> None:
    """
    Export each notebook to HTML, then run a clean Zensical build.

    Parameters
    ----------
    src : Path, default=Path("src/analog_daddy/clanker/references/notebook")
        Directory containing the marimo notebooks.
    dest : Path, default=Path("docs/notebook")
        Directory for the exported HTML files.
    """
    dest.mkdir(parents=True, exist_ok=True)
    for nb in sorted(src.glob("*.py")):
        html = dest / f"{nb.stem}.html"
        print("Exporting", nb, "→", html)
        subprocess.run(
            [
                "uv",
                "run",
                "marimo",
                "export",
                "html",
                "--sandbox",
                nb,
                "--output",
                html,
            ],
            check=True,
        )
    print("Building documentation")
    subprocess.run(
        ["uv", "run", "--group", "docs", "zensical", "build", "--clean"],
        check=True,
    )


if __name__ == "__main__":
    app()
