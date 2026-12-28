#!/usr/bin/env python3
"""Verify preserved domain bytes and projected knowledge/instructions in every runtime."""
import argparse, hashlib, json, zipfile
from pathlib import Path

def sha(data):
    return hashlib.sha256(data).hexdigest()

def require(condition, message):
    if not condition:
        raise SystemExit(message)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--project-root', type=Path, default=Path('.'))
    parser.add_argument('--version', required=True)
    args = parser.parse_args()
    root = args.project_root
    baseline = json.loads((root/'tests/legacy-domain-sha256.json').read_text())
    for name, digest in baseline.items():
        require(sha((root/name).read_bytes()) == digest, f'Domain source changed: {name}')
    canonical = (root/'assistant/instructions.md').read_bytes().strip()
    knowledge = {Path(name).name:digest for name, digest in baseline.items() if name.startswith('knowledge/')}
    require(len(knowledge)==15, 'Expected exactly 15 canonical Knowledge files')
    projections = {
        'chat':('assistant/instructions.md',),
        'claude-project':('project/instructions.md',),
        'claude-skills':('skills/arduino-projektassistans/SKILL.md',),
        'claude-plugin':('skills/arduino-projektassistans/SKILL.md',),
        'opencode':('AGENTS.md',),
        'plugin':('skills/arduino-projektassistans/SKILL.md',),
    }
    for target, instructions in projections.items():
        path=root/'dist'/f'arduino-projektassistent-{target}-{args.version}.zip'
        with zipfile.ZipFile(path) as z:
            require(z.testzip() is None, f'Corrupt archive: {path}')
            names=z.namelist()
            require(not any(n.lower().endswith('.zip') for n in names), f'Nested ZIP in {target}')
            require(not any(n.endswith('.py') for n in names), f'Build/test scripts leaked to {target}')
            for instr in instructions:
                require(canonical in z.read(instr), f'Canonical behavior missing: {target}:{instr}')
            for name,digest in knowledge.items():
                matches=[n for n in names if Path(n).name==name]
                require(bool(matches),f'{target}: missing {name}')
                require(all(sha(z.read(n))==digest for n in matches), f'{target}: altered Knowledge {name}')
            print(f'PASS: {target}, canonical behavior and 15/15 Knowledge')
    print('PASS: source and all six runtime projections; host behavior not tested.')

if __name__=='__main__':
    main()
