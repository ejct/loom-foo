"""Stage the exact authorized additive distribution for Loom-foo 0.101.0."""
from pathlib import Path
import shutil,sys
from build_public_release import load_index
root=Path(__file__).resolve().parents[1]
out=Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=False)
overlay=root/'release/0.101.0-complete-docs'
for name in load_index(root/'release/0.101.0.complete.json'):
    overlay_file=overlay/(name+'.payload')
    source=overlay_file if overlay_file.is_file() else root/name
    if not source.is_file() or source.is_symlink():
        raise ValueError(f'Expected regular file: {name}')
    dest=out/name
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(source,dest)
