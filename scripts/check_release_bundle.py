#!/usr/bin/env python3
"""Verify the release stays below Play's app DEX enforcement size floor."""
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile

bundle, mapping = map(Path, sys.argv[1:])
with ZipFile(bundle) as archive:
    dex = [item for item in archive.infolist()
           if re.fullmatch(r"[^/]+/dex/classes(?:[0-9]+)?\.dex", item.filename)]
    if not dex:
        raise SystemExit("Missing DEX files")
    size = sum(item.file_size for item in dex)
    metadata = [name for name in archive.namelist()
                if name.startswith("BUNDLE-METADATA/")]
    if not any(b"~~R8{" in archive.read(item) for item in dex):
        raise SystemExit("No R8 marker found in the bundle")
    if not any(name.endswith("/r8.json") for name in metadata):
        raise SystemExit("No R8 statistics metadata found in the bundle")
if not mapping.is_file() or not mapping.stat().st_size:
    raise SystemExit("Missing release mapping")
print(json.dumps({
    "bundle": bundle.name,
    "sha256": hashlib.sha256(bundle.read_bytes()).hexdigest(),
    "dex_bytes": size,
    "dex_files": len(dex),
    "r8_metadata": [name for name in metadata if name.endswith("/r8.json")],
    "mapping_bytes": mapping.stat().st_size,
}, indent=2))
# Use decimal MB as the conservative boundary. If the app grows, measure
# all applicable optimization percentages with Google's android analyze.
if size >= 10_000_000:
    raise SystemExit("DEX at or above 10 MB: assess Play optimization metrics before release")
