# Usage

Detailed usage documentation is available as
[marimo notebooks](https://marimo.io/).

> [!WARNING]
> This is still a Work-in-progress.

{% for nb in extra.notebooks %}

- [{{ nb }}](notebook/{{ nb }}.html)

{% endfor %}

## Agent skills

An [agent skill](https://agentskills.io/home) is bundled with this package. Tell
your clanker to run this command.

```sh
uv run analog_daddy ai --help
```
