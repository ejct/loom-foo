#!/usr/bin/env python3
"""Stage a validation-only preview. Never creates approval metadata or a release ZIP."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil

from build_public_release import safe_path

ROOT = Path(__file__).resolve().parents[1]


def stage(root: Path, out: Path) -> int:
    version = json.loads((root / "SKILL_INVENTORY.json").read_text(encoding="utf-8"))["bundle_version"]
    if not isinstance(version, str) or re.fullmatch(r"\d+\.\d+\.\d+", version) is None:
        raise ValueError("Invalid preview bundle version")
    preview = json.loads((root / f"release/{version}.preview.json").read_text(encoding="utf-8"))
    if preview.get("origin") != "unapproved-source-preview" or preview.get("approved_by_owner") is not False:
        raise ValueError("Preview index must be explicitly unapproved")
    if preview.get("bundle_version") != version:
        raise ValueError("Preview index version mismatch")
    expected = preview["files"]
    release = json.loads((root / "release/0.101.0.json").read_text(encoding="utf-8"))
    names = {n for n in release["files"] if not n.startswith("skills/")}
    names.update(p.relative_to(root).as_posix() for p in (root / "skills").rglob("*") if p.is_file() or p.is_symlink())
    if names != set(expected):
        raise ValueError(f"Preview path mismatch: missing={sorted(set(expected) - names)}, extra={sorted(names - set(expected))}")
    if out.exists() or out.resolve().is_relative_to(root.resolve()):
        raise ValueError("Preview must use a new directory outside the source")
    for name in sorted(names):
        safe_path(name)
        src = root / name
        if not src.is_file() or src.is_symlink() or not src.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"Unsafe preview path: {name}")
        if hashlib.sha256(src.read_bytes()).hexdigest() != expected[name]:
            raise ValueError(f"Preview digest mismatch: {name}")
    out.mkdir(parents=True)
    for name in sorted(names):
        dest = out / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / name, dest)
    return len(names)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    print(f"Staged {stage(ROOT, p.parse_args().output)} preview files for validation only")
