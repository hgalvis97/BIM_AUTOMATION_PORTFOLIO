# -*- coding: utf-8 -*-
"""Nonrecursive discovery only: never opens or inspects RFA contents."""

import os
import re

from p05_family_audit.configuration import STRING_TYPES

BACKUP_PATTERN = re.compile(r"\.[0-9]{4}\.rfa$", re.IGNORECASE)


class DiscoveryError(ValueError):
    """The selected folder cannot provide a reliable file list."""


def discover_families(folder):
    """Return absolute paths and basenames sorted independently of OS order.

    Four-digit numbered backups, directories and symbolic links are excluded.
    Case-only name collisions are rejected to keep the same input unambiguous
    across Windows and Cloud filesystems. Duplicate content is not deduplicated.
    """
    if not isinstance(folder, STRING_TYPES) or not folder.strip():
        raise DiscoveryError("Select a nonblank folder path.")
    folder = os.path.abspath(folder)
    if not os.path.isdir(folder):
        raise DiscoveryError("Selected folder does not exist or is not a directory.")
    try:
        names = sorted(os.listdir(folder), key=lambda name: (name.lower(), name))
        files, backups, seen = [], [], set()
        for name in names:
            path = os.path.join(folder, name)
            if not name.lower().endswith(".rfa"):
                continue
            if os.path.islink(path) or not os.path.isfile(path):
                continue
            if BACKUP_PATTERN.search(name):
                backups.append(name)
                continue
            folded = name.lower()
            if folded in seen:
                raise DiscoveryError("Case-insensitive filename collision: " + name)
            seen.add(folded)
            files.append({"file_name": name, "relative_path": name, "path": path})
        return {"folder": folder, "files": files, "excluded_backups": backups}
    except (IOError, OSError) as error:
        raise DiscoveryError("Cannot enumerate selected folder: {0}".format(error))
