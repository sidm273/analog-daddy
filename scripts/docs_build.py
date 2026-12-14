import subprocess
from pathlib import Path

src = Path("src/analog_daddy/clanker/references/notebook")
dest = Path("docs/notebook")
dest.mkdir(parents=True, exist_ok=True)

for nb in src.glob("*.py"):
    subprocess.run(
        [
            "uv",
            "run",
            "marimo",
            "export",
            "html",
            "--sandbox",
            str(nb),
            "--output",
            str(dest / f"{nb.stem}.html"),
        ],
        check=True,
    )

subprocess.run(
    ["uv", "run", "--group", "docs", "zensical", "build", "--clean"],
    check=True,
)
