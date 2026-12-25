"""Regression tests for deprecated Home Assistant aliases (issue #58).

Home Assistant 2026.11 emits runtime deprecation warnings for:

- ``config_entries.CONN_CLASS_CLOUD_POLL`` (removal in HA Core 2027.5.0,
  no replacement -- the attribute is a YAML-era vestige that nothing reads)
- ``device_tracker.config_entry.TrackerEntity`` (removal in HA Core 2027.6,
  canonical import: ``homeassistant.components.device_tracker.TrackerEntity``)

The checks here are deliberately AST-based on the integration *source*:
they fire regardless of which HA version the test venv pins (the suite runs
against homeassistant 2026.2.3, which predates the runtime warnings) and
without importing ``homeassistant`` at all.
"""

from __future__ import annotations

import ast
from pathlib import Path

INTEGRATION_DIR = Path(__file__).parents[1] / "custom_components" / "fmd"

# (module, name) pairs whose import is deprecated by Home Assistant.
FORBIDDEN_IMPORTS = {
    ("homeassistant.config_entries", "CONN_CLASS_CLOUD_POLL"),
    ("homeassistant.components.device_tracker.config_entry", "TrackerEntity"),
    ("homeassistant.components.device_tracker.config_entry", "BaseTrackerEntity"),
    ("homeassistant.components.device_tracker.config_entry", "ScannerEntity"),
    ("homeassistant.components.device_tracker.config_entry", "SourceType"),
}


def _integration_sources() -> list[Path]:
    return sorted(INTEGRATION_DIR.glob("*.py"))


def _imported_names(tree: ast.AST) -> set[tuple[str, str]]:
    """Return every (module, name) pair imported anywhere in the tree."""
    found: set[tuple[str, str]] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            for alias in node.names:
                found.add((node.module, alias.name))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                found.add((alias.name, alias.name))
    return found


def test_no_deprecated_config_entries_constant() -> None:
    """CONN_CLASS_CLOUD_POLL must not be referenced (issue #58, warning 1)."""
    for path in _integration_sources():
        source = path.read_text(encoding="utf-8")
        assert "CONN_CLASS_CLOUD_POLL" not in source, (
            f"{path.name} references deprecated config_entries.CONN_CLASS_CLOUD_POLL"
            " (HA Core removal 2027.5.0, no replacement) -- issue #58"
        )


def test_tracker_aliases_imported_from_canonical_module() -> None:
    """device_tracker entities must come from the canonical module (issue #58, warning 2)."""
    for path in _integration_sources():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        bad = _imported_names(tree) & FORBIDDEN_IMPORTS
        assert not bad, (
            f"{path.name} imports deprecated aliases: {sorted(bad)} -- import from"
            " homeassistant.components.device_tracker instead (HA Core removal"
            " 2027.6) -- issue #58"
        )
