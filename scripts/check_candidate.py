#!/usr/bin/env python3
"""Non-publication validation of the exact candidate. No approval is created."""
import argparse, hashlib, json, pathlib, re, sys, ast, subprocess
from urllib.parse import unquote
import yaml
import build_public_release as gate
import validate_skill_taxonomy as taxonomy
import validate_skill_ui as ui

def require(condition, message):
    if not condition: raise ValueError(message)

def check(root):
    files={p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob('*') if p.is_file()}
    for n,raw in files.items():
        gate.safe_path(n);gate.scan_content(n,raw)
        if n.endswith('.py'): ast.parse(raw,filename=n)
        if n.endswith('.json'): json.loads(raw)
        if n.endswith(('.yaml','.yml')): yaml.safe_load(raw)
    gate.validate_complete_release(root,files)
    inv=json.loads(files['SKILL_INVENTORY.json']);ids={x['id']:x['version'] for x in inv['skills']}
    require(len(ids)==len(inv['skills']),'Duplicate IDs')
    for sid,version in ids.items():
        p=root/'skills'/sid/'SKILL.md'; data=taxonomy.frontmatter(p.read_text(),p)
        require(data['name']==sid and str(data['metadata']['version'])==version, f'{sid}: inventory/frontmatter mismatch')
    m,errors=taxonomy.audit(root);require(not errors,str(errors));require(not ui.run(root),str(ui.run(root)))
    a=json.loads(files['plugin.json']);b=json.loads(files['.codex-plugin/plugin.json']);g=json.loads(files['.antigravity-plugin/plugin.json']);i=a['extensions']['com.openai']['interface']
    require(i==b['interface'],'interface drift');require(i['defaultPrompt']==g['suggestedPrompts']==['loom-foo'],'invocation drift');require(i['shortDescription']=='Kung fu for your agents.','tagline drift');require(len(i['shortDescription'])<=30,'short description over 30 chars');require(a['extensions']['com.openai']['onboardingSkill']==b['extensions']['com.openai']['onboardingSkill'],'onboarding drift');require(a['extensions']['com.openai']['onboardingSkill'].removeprefix('./') in files,'onboarding missing');require(b['skills']=='./skills','Codex path drift')
    broken=[]
    for n,raw in files.items():
        if not n.endswith('.md'):continue
        for link in re.findall(r'\]\(([^)\s]+)\)',raw.decode()):
            if link.startswith(('https://','http://','#','mailto:','<')):continue
            link=unquote(link.split('#')[0]);dest=(root/n).parent/link
            if link and not dest.exists():broken.append((n,link))
    require(not broken, 'Unresolved relative Markdown links: '+repr(broken))
    print(f'PASS: {len(files)} payload files; {len(ids)} skills; {len(set(m.values()))} families; five manifest identities; inventory versions; UI; privacy/path checks; local Markdown links; syntax')
    print('LIMIT: static validation only, no runtime, rights, owner approval, marketplace, remote URL, or full semantic confidentiality proof.')
    return files
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=pathlib.Path);a=p.parse_args();check(a.source.resolve())
