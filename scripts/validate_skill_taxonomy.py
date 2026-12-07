#!/usr/bin/env python3
"""Check Loom-foo skill IDs, one primary family and a reproducible catalog.

Static only: does not test agent runtime activation, execution or private sharing.
"""
from __future__ import annotations
import argparse
import pathlib
import re
import sys

try:
    import yaml
except ImportError as exc:
    raise SystemExit("FAIL: PyYAML is required; no silent validation skip") from exc

FAMILIES = ("planning", "engineering", "research", "knowledge", "writing", "design")
NAME_RE = re.compile(r"^loom-foo-[a-z0-9]+(?:-[a-z0-9]+)*$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")

class UniqueKeyLoader(yaml.SafeLoader):
    pass

def _unique_mapping(loader, node):
    result = {}
    for k, v in node.value:
        key = loader.construct_object(k)
        if key in result:
            raise ValueError(f"duplicate YAML key: {key!r}")
        result[key] = loader.construct_object(v)
    return result

UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique_mapping)

def frontmatter(src: str, path: pathlib.Path) -> dict:
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", src, re.S)
    if not m:
        raise ValueError(f"{path}: missing/unterminated YAML frontmatter")
    value = yaml.load(m.group(1), Loader=UniqueKeyLoader)
    if not isinstance(value, dict):
        raise ValueError(f"{path}: frontmatter is not a map")
    return value

def audit(root: pathlib.Path) -> tuple[dict[str, str], list[str]]:
    skills = root / "skills"
    entries = sorted(skills.glob("*/SKILL.md"))
    errors=[]
    if not entries:
        return {}, ["no skills/*/SKILL.md found"]
    mapping={}
    for p in entries:
        try:
            data = frontmatter(p.read_text(encoding="utf-8-sig"), p)
            sid = data.get("name")
            if not isinstance(sid, str) or not NAME_RE.fullmatch(sid) or len(sid)>64:
                raise ValueError(f"invalid name {sid!r}")
            if p.parent.name != sid:
                raise ValueError("name does not match parent directory")
            desc=data.get("description")
            if not isinstance(desc,str) or not 1<=len(desc)<=1024:
                raise ValueError("missing/invalid description")
            metadata=data.get("metadata")
            if not isinstance(metadata,dict) or not all(isinstance(k,str) and isinstance(v,str) for k,v in metadata.items()):
                raise ValueError("metadata must be a string-to-string map")
            family=metadata.get("family")
            if family not in FAMILIES:
                raise ValueError(f"missing/unknown primary family {family!r}")
            version=metadata.get("version")
            if not isinstance(version,str) or not VERSION_RE.fullmatch(version):
                raise ValueError("metadata.version is not semver string")
            if sid in mapping:
                raise ValueError(f"duplicate skill ID {sid}")
            mapping[sid]=family
        except (OSError, UnicodeError, yaml.YAMLError, ValueError) as exc:
            errors.append(f"{p}: {exc}")
    # Every immediate child is a skill dir, not an unclassified loose package.
    for d in sorted(skills.iterdir()):
        if d.is_dir() and not (d/'SKILL.md').is_file():
            errors.append(f"{d}: missing SKILL.md")
    return mapping, errors

def catalog(mapping: dict[str,str]) -> str:
    counts={f:sum(x==f for x in mapping.values()) for f in FAMILIES}
    lines=["# Loom-foo — Skill families (derived)", "", "Generated from `skills/*/SKILL.md` via `scripts/validate_skill_taxonomy.py --catalog`.", "This is a navigational view, **not** an independent classification authority, host router or distribution status.", "", "| Family | Skills |", "| --- | ---: |"]
    for family in FAMILIES:
        lines.append(f"| `{family}` | {counts[family]} |")
    lines += ["", "| Skill ID | Primary family |", "| --- | --- |"]
    for sid in sorted(mapping):
        lines.append(f"| `{sid}` | `{mapping[sid]}` |")
    lines += ["",f"Total: **{len(mapping)}** independently installable skills. Family is descriptive metadata; it does not imply an installed parent or automatic routing.",""]
    return "\n".join(lines)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parents[1])
    p.add_argument("--catalog",action="store_true")
    p.add_argument("--check-catalog",action="store_true")
    ns=p.parse_args()
    mapping, errors=audit(ns.root)
    if errors:
        for error in errors:print("FAIL:",error,file=sys.stderr)
        return 1
    text=catalog(mapping)
    if ns.catalog:
        print(text,end="")
    elif ns.check_catalog:
        path=ns.root/"docs"/"SKILL_FAMILIES.md"
        if not path.is_file() or path.read_text(encoding="utf-8")!=text:
            print(f"FAIL: derived catalog is stale: {path}",file=sys.stderr)
            return 1
    else:
        print(f"PASS: {len(mapping)} skills classified in {len(FAMILIES)} allowed families")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
