"""Coordinate selection and validation without depending on pyRevit."""

from p05_family_audit.configuration import load_standards
from p05_family_audit.discovery import discover_families


def prepare_scan(select_configuration, select_folder):
    """Validate before folder selection/discovery; cancellation is terminal.

    Callbacks enable behavioral checks without mocking Autodesk documents.
    Selection preflight intentionally has no document-opening callback at all.
    """
    configuration_path = select_configuration()
    if not configuration_path:
        return {"status": "CANCELLED"}
    standards = load_standards(configuration_path)
    folder = select_folder()
    if not folder:
        return {"status": "CANCELLED"}
    discovery = discover_families(folder)
    return {"status": "READY", "standards": standards,
            "configuration_path": configuration_path, "discovery": discovery}
