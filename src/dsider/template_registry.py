from importlib.resources import files

TEMPLATES = {
    "base": str(files("dsider.templates").joinpath("copier", "base")),
}
