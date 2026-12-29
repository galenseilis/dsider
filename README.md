# dsider
Data science project templating and maintenance.

## Quick start

Use Python 3.13 or newer and [uv](https://docs.astral.sh/uv/). From the
repository root, install the project and inspect the available templates:

```sh
uv sync
uv run dsider --version
uv run dsider list
```

`list` prints template IDs. The bundled [base template](src/dsider/templates/copier/base/)
provides a Python project layout with directories for data, models and
pipelines.

## Creating and updating projects

- `uv run dsider new base my-project` asks Copier to render the `base`
  template into the destination directory `my-project`. The template also
  prompts for a project name. If Copier reports that the local template
  must be a directory, see [the template lookup issue](https://github.com/galenseilis/dsider/issues/8).
- `uv run dsider update my-project` delegates to Copier's update command.
  Point it at an existing Copier project with saved answers and a
  versioned template, not at an empty directory.

Run `uv run dsider --help` or append `--help` to a subcommand to see its
arguments without creating or changing a project.

# TODO

- Add language extensions to the template.
