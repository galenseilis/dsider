from pathlib import Path

from dsider.template_registry import TEMPLATES


def test_base_template_resolves_to_existing_path():
    path = Path(TEMPLATES["base"])
    assert path.exists()
    assert (path / "copier.yml").exists()
