#!/usr/bin/env python3
"""Stage the exact approved payload from the current public checkout."""
import hashlib, json, pathlib, sys, shutil
root=pathlib.Path(__file__).resolve().parents[1]
out=pathlib.Path(sys.argv[1])
index=json.loads((root/(sys.argv[2] if len(sys.argv)>2 else 'release/0.100.0.json')).read_text())
assert index['approved_by_owner'] is True and index['origin']=='reviewed-generic-source'
assert not out.exists()
files=index['files']
actual={p.relative_to(root).as_posix() for p in (root/'skills').rglob('*') if p.is_file()}
assert actual=={p for p in files if p.startswith('skills/')}, 'Unindexed skill path'
for rel,digest in files.items():
    src=root/rel
    assert src.resolve().is_relative_to(root) and not src.is_symlink()
    raw=src.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest, rel
    target=out/rel
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(raw)
