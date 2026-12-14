#!/usr/bin/env python3
"""Read-only source inspection; explicit --write regenerates the Markdown view."""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

ID = re.compile(r"(?<![\w-])loom-foo-[a-z0-9]+(?:-[a-z0-9]+)*(?![\w-])")
MARK = re.compile(r"^<!-- loom-foo (Execution Lifecycle|Answer Receipt) (v[\d.]+): (shared L1 projection|shared presentation projection[^>]*) -->$")


def inspect(root):
    inventory_raw = (root / 'SKILL_INVENTORY.json').read_bytes()
    inventory = json.loads(inventory_raw.decode('utf-8'))
    entries = inventory['skills']
    ids = [s['id'] for s in entries]
    if len(set(ids)) != len(ids) or any(ID.fullmatch(i) is None for i in ids):
        raise ValueError('Invalid or duplicate inventory identity')
    actual = {p.parent.name for p in (root / 'skills').glob('*/SKILL.md')}
    if actual != set(ids):
        raise ValueError(f'Inventory/source mismatch: missing={sorted(set(ids)-actual)} extra={sorted(actual-set(ids))}')
    known = set(ids)
    nodes, shared = [], defaultdict(list)
    for entry in sorted(entries, key=lambda x:x['id']):
        name = entry['id']; path = f'skills/{name}/SKILL.md'
        raw = (root / path).read_bytes(); lines = raw.decode('utf-8').splitlines()
        # Frontmatter is discovery metadata, not the operational body.
        start = 0
        if lines and lines[0] == '---':
            try: start = lines.index('---', 1) + 1
            except ValueError: raise ValueError(f'Unterminated frontmatter: {path}')
        skip = set(); blocks = []
        for n, line in enumerate(lines[start:], start):
            m = MARK.fullmatch(line)
            if not m: continue
            j = n + 1
            while j < len(lines) and not lines[j].strip(): j += 1
            end = j
            while end < len(lines) and lines[end].strip() and not lines[end].startswith('<!--') and not lines[end].startswith('#'):
                end += 1
            if j == end: raise ValueError(f'Empty marked projection: {path}:{n+1}')
            body = '\n'.join(lines[j:end])
            digest = hashlib.sha256(body.encode()).hexdigest()
            key = (m[1], m[2], digest)
            shared[key].append({'skill':name, 'path':path, 'line':n+1})
            blocks.append({'kind':m[1], 'version':m[2], 'sha256':digest, 'line':n+1})
            skip.update(range(n,end))
        targets = defaultdict(list); unresolved = defaultdict(list)
        for n,line in enumerate(lines[start:],start):
            if n in skip: continue
            for t in sorted(set(ID.findall(line)) - {name}):
                (targets if t in known else unresolved)[t].append(n+1)
        nodes.append({'id':name, 'version':entry['version'], 'path':path,
                      'sha256':hashlib.sha256(raw).hexdigest(), 'shared_projections':blocks,
                      'local_name_mentions':dict(sorted(targets.items())),
                      'names_outside_inventory':dict(sorted(unresolved.items()))})
    groups = [{'kind':k[0],'version':k[1],'sha256':k[2],'members':v} for k,v in sorted(shared.items())]
    return {'scope':'inventory-matched SKILL.md roots; excludes frontmatter and marked shared projection bodies from local mentions',
            'meaning':'Lexical mentions only, not dependencies, semantic ownership, activation, or runtime execution.',
            'bundle_version':inventory.get('bundle_version'),
            'inventory_sha256':hashlib.sha256(inventory_raw).hexdigest(),
            'root_set_sha256':hashlib.sha256(''.join(n['path']+'\t'+n['sha256']+'\n' for n in nodes).encode()).hexdigest(),
            'roots':nodes, 'shared_projection_groups':groups}


def short(s):
    return s.removeprefix('loom-foo-')


def link(path, line, label):
    return f'[{label}]({path}#L{line})'


def render(data):
    nodes = data['roots']; groups = data['shared_projection_groups']
    out = ['# Method map — source index', '',
           'Generated from the inventory and `SKILL.md` roots in this checkout by `scripts/inspect_method_structure.py`.',
           'This is a navigation view of source text, not a semantic dependency graph, execution trace, or evaluation of effectiveness.',
           'References, prose aliases, and indirect relations require further source inspection. Local name mentions can be conditional, negative, historical, or illustrative.', '',
           f"Inventory version: `{data['bundle_version']}` · {len(nodes)} roots.",
           f"Inventory SHA-256: `{data['inventory_sha256']}`. Root-set SHA-256: `{data['root_set_sha256']}` (sorted path, tab, raw SHA-256, LF).", '',
           'See [Method structure](METHOD_STRUCTURE.md) for examples of how to inspect contracts and distinguish relationship types.', '',
           '## Marked shared projections', '',
           'Identical paragraph bodies within the same marker kind/version are grouped by SHA-256 (normalized LF). A repeated projection is one shared text pattern, not many independent dependency observations.', '',
           '| Projection | Roots | Representative source | Content fingerprint |', '| --- | ---: | --- | --- |']
    gid = {}
    for i,g in enumerate(groups,1):
        label=f'P{i}'; gid[(g['kind'],g['version'],g['sha256'])]=label; first=g['members'][0]
        out.append(f"| {label} · {g['kind']} {g['version']} | {len(g['members'])} | {link(first['path'],first['line'],short(first['skill']))} | `{g['sha256']}` |")
    out.extend(['', '## Local root mentions', '',
                'Each mention link opens its first occurrence in the **source** skill. Follow the named target root to inspect its contract. Shared projection bodies are excluded here; unmarked repetitions are not collapsed.', '',
                '| Root (version) | Shared projections | Other named skills (first source occurrence) | Names outside inventory |', '| --- | --- | --- | --- |'])
    for n in nodes:
        p=n['path']; labels=', '.join(gid[(b['kind'],b['version'],b['sha256'])] for b in n['shared_projections']) or '—'
        def names(items): return ', '.join(link(p,lines[0],short(t)) for t,lines in items.items()) or '—'
        out.append(f"| [{short(n['id'])}]({p}) `{n['version']}` | {labels} | {names(n['local_name_mentions'])} | {names(n['names_outside_inventory'])} |")
    out.extend(['', 'Names outside the inventory are lexical observations, not automatically broken references. They can identify an optional external or historical method.', '',
                'Regenerate after source or inventory changes: `python3 scripts/inspect_method_structure.py --write`. Check freshness: `python3 scripts/inspect_method_structure.py --check`. For exact line sets and root hashes: `python3 scripts/inspect_method_structure.py --json`.', ''])
    return '\n'.join(out)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent.parent)
    mode=p.add_mutually_exclusive_group(); mode.add_argument('--json',action='store_true'); mode.add_argument('--write',action='store_true'); mode.add_argument('--check',action='store_true')
    a=p.parse_args(); data=inspect(a.root); result=render(data)
    target=a.root/'METHOD_MAP.md'
    if a.json: print(json.dumps(data,indent=2,ensure_ascii=False))
    elif a.write: target.write_bytes(result.encode('utf-8'))
    elif a.check:
        if not target.is_file() or target.read_bytes()!=result.encode('utf-8'):
            p.exit(1,'METHOD_MAP.md is missing or stale; regenerate and inspect the delta.\n')
        print('Method map matches current source.')
    else: print(result,end='')


if __name__=='__main__': main()
