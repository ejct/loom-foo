#!/usr/bin/env python3
"""Validate loom-foo UI metadata and clean-release inventory (STATIC only)."""
from pathlib import Path
import argparse, json, re, sys
import yaml

def run(root: Path) -> list[str]:
    issues=[]
    skills=sorted((root/'skills').glob('*/SKILL.md'))
    if not skills: return ['No skills/*/SKILL.md found']
    for skill in skills:
        sid=skill.parent.name
        try:
            m=re.match(r'\A---\s*\n(.*?)\n---',skill.read_text(encoding='utf-8-sig'),re.S)
            if not m: raise ValueError('missing YAML frontmatter')
            main=yaml.safe_load(m.group(1))
            if main.get('name')!=sid: raise ValueError('folder/name mismatch')
            ui=skill.parent/'agents'/'openai.yaml'
            if not ui.is_file(): raise ValueError('missing UI configuration')
            data=yaml.safe_load(ui.read_text(encoding='utf-8'))
            if not isinstance(data,dict) or not isinstance(data.get('interface'),dict): raise ValueError('invalid UI mapping')
            vals=data['interface']
            for k in ('display_name','short_description'):
                if not isinstance(vals.get(k),str) or not vals[k].strip(): raise ValueError('missing '+k)
                if '\n' in vals[k]: raise ValueError('multiline '+k)
            if len(vals['short_description'])>64: raise ValueError('short_description over 64 chars')
            if vals['display_name']==sid or vals['display_name'].startswith('loom-foo-'): raise ValueError('nonhuman display_name')
            if vals.get('brand_color')!='#F2B705': raise ValueError('unexpected brand_color')
        except (OSError, UnicodeError, yaml.YAMLError, ValueError, AttributeError) as e:
            issues.append(f'{sid}: {e}')
    for p in root.rglob('*'):
        if p.is_file() and (p.suffix=='.pyc' or '__pycache__' in p.parts): issues.append('Transient file shipped: '+str(p.relative_to(root)))
    for mf in ('plugin.json','.codex-plugin/plugin.json'):
        try:
            data=json.loads((root/mf).read_text(encoding='utf-8'))
            if data.get('name')!='loom-foo': issues.append(mf+': wrong plugin name')
        except (OSError,ValueError) as e: issues.append(mf+': '+str(e))
    try:
        a=json.loads((root/'plugin.json').read_text(encoding='utf-8'))
        b=json.loads((root/'.codex-plugin/plugin.json').read_text(encoding='utf-8'))
        if a.get('version')!=b.get('version'): issues.append('Manifest version mismatch')
    except (OSError,ValueError): pass
    return issues

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);ns=a.parse_args()
    failures=run(ns.root)
    for f in failures: print('FAIL:',f,file=sys.stderr)
    if failures: raise SystemExit(1)
    print('PASS: UI metadata, manifest identity, and transient-file scan')
