#!/usr/bin/env python3
"""Independent 0.101.2 feature and delivery acceptance, not a runtime test."""
import json, pathlib, sys
PREFIX="skills/loom-foo-"
REQUIREMENTS={
"Reuse safety": [("skill-safety/SKILL.md","Before incorporating third-party skill instructions")],
"Recurring failures": [("failure-learning/SKILL.md","consult `loom-foo-skill-maintenance`")],
"Safety entry / preinstall": [("skill-safety/SKILL.md","Pre-install Check"),("execution-control/SKILL.md","before any installation"),("skill-safety/references/INSTALL_REQUEST.md","same reviewed artifact")],
"Safety entry / installed": [("skill-safety/SKILL.md","Skill Rescue"),("skill-safety/references/ALREADY_INSTALLED.md","execution")],
"Fact Checking": [("fact-checking/SKILL.md","claim"),("fact-checking/references/CLAIM_ANALYSIS.md","claim"),("fact-checking/references/CITATION_INTEGRITY.md","citation")],
"Rollback": [("skill-maintenance/SKILL.md","SKILL_CHANGE_ROLLBACK.md"),("skill-maintenance/references/SKILL_CHANGE_ROLLBACK.md","do not silently erase later independent work")],
"Adaptation": [("skill-maintenance/SKILL.md","SKILL_ADAPTATION.md"),("skill-maintenance/references/SKILL_ADAPTATION.md","immutable provider skill")],
"Portfolio": [("skill-maintenance/SKILL.md","SKILL_PORTFOLIO_OPTIMIZATION.md"),("skill-maintenance/references/SKILL_PORTFOLIO_OPTIMIZATION.md","No obligation to reduce skill count")],
"Intent": [("intent-understanding/SKILL.md","explicit scope restrictions")],
"Magic Word": [("magic-word/SKILL.md","Decision transparency")],
"Source recovery": [("execution-control/SKILL.md","recover clipping"),("execution-control/references/FULL_SOURCE_DELIVERY.md","contiguous")],
"Recipient perspective": [("prose-writing/SKILL.md","PROFESSIONAL_WRITING.md"),("prose-writing/references/PROFESSIONAL_WRITING.md","each materially distinct recipient perspective")],
"Discovery": [("execution-control/SKILL.md","incomplete catalog delivery")],
"Receipt": [("execution-control/SKILL.md","Answer Receipt v0.4.1"),("execution-control/SKILL.md","State model-reported provenance")],
"Opt-out": [("execution-control/SKILL.md","opt-outs before journal access")],
"Reference reuse": [("execution-control/SKILL.md","exact current content identity")],
}

DOCS=("README.md","README.uk.md","WHATS_NEW.md","WHATS_NEW.uk.md")
CANONICAL="https://github.com/ejct/loom-foo/releases/download/v0.101.2/loom-foo-0.101.2.zip"

def violations(files):
    issues=[]
    for label, criteria in REQUIREMENTS.items():
        for rel, phrase in criteria:
            name=PREFIX+rel
            if phrase.casefold() not in files.get(name,b"").decode().casefold():
                issues.append(f"{label}: missing reviewed contract ({name}: {phrase})")
    for name in DOCS:
        s=files.get(name,b"").decode()
        if CANONICAL not in s or "Skill Maintenance" not in s:
            issues.append(f"{name}: missing canonical release or feature")
    for name in DOCS[:2]:
        s=files.get(name,b"").decode()
        for phrase in ("loom-foo-skill-maintenance","SHA256SUMS.txt","shasum -a 256","sha256sum","gemini extensions install \"/path/to/extracted-loom-foo\""):
            if phrase not in s: issues.append(f"{name}: missing reader check: {phrase}")
        if "gemini extensions install https://" in s: issues.append(f"{name}: ambiguous Git snapshot")
    try:
        inventory=json.loads(files["SKILL_INVENTORY.json"])
        if inventory["bundle_version"]!="0.101.2" or len(inventory["skills"])!=57:
            issues.append("Wrong package or skill count")
        ids={x["id"] for x in inventory["skills"]}
        if len(ids)!=57 or not {PREFIX.split("/")[1]+i for i in ("skill-maintenance","skill-safety","fact-checking")}<=ids:
            issues.append("Missing required inventories or duplicate identity")
    except (KeyError,ValueError,TypeError):
        issues.append("Missing inventory")
    return issues

if __name__=="__main__":
    root=pathlib.Path(sys.argv[1])
    files={p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob("*") if p.is_file()}
    errors=violations(files)
    if errors: sys.exit("\n".join(errors))
    print(f"PASS: {len(REQUIREMENTS)} feature groups and EN/UK reader contracts; static only.")
