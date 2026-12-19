#!/usr/bin/env python3
"""Offline structural validator for the canonical AI-assisted development playbook.

No external dependencies or network calls. Checks are intentionally scoped to content
integrity: references/claims still require human editorial review.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / 'PLAYBOOK.md'
EDITION = '1.2'
TEMPLATES = list('ABCDEFGHIJKLMNOPQR')


def validate(text: str, files: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    if len(text) < 25000:
        errors.append('PLAYBOOK.md appears unexpectedly short')
    if not text.startswith('# AI-Assisted Software Development\n'):
        errors.append('Unexpected playbook title')
    versions = re.findall(r'^\*\*Version:\*\* ([0-9]+\.[0-9]+)\s*$', text, re.M)
    if versions != [EDITION]:
        errors.append(f'Canonical PLAYBOOK.md is not v{EDITION}')
    parts = [m.group(1) for m in re.finditer(r'^# Part (I|II|III)\b', text, re.M)]
    if parts != ['I', 'II', 'III']:
        errors.append(f'Expected Parts I, II and III, found: {parts}')
    letters = re.findall(r'^## Template ([A-Z])\s*[—-]', text, re.M)
    if letters != TEMPLATES:
        errors.append(f'Expected exactly Templates A–R in order, found: {letters}')
    sections = [int(n) for n in re.findall(r'^## (\d+)\. ', text, re.M)]
    if sections != list(range(1, 16)):
        errors.append(f'Expected sections 1–15 in order, found: {sections}')
    match = re.search(r'^## 5\. The development workflow:.*?^## 6\.', text, re.M | re.S)
    phase_section = match.group(0) if match else ''
    phases = [int(n) for n in re.findall(r'^\| \*\*(\d+)\. [^*]+\*\* \|', phase_section, re.M)]
    if phases != list(range(9)):
        errors.append(f'Expected nine development phases 0–8, found: {phases}')
    model_section = re.search(r'^### Four development operating models.*?(?=^## 2\.)',
                              text, re.M | re.S)
    models = re.findall(r'^\| ([1-4]) — ', model_section.group(0) if model_section else '', re.M)
    if models != list('1234'):
        errors.append(f'Expected four development models 1–4, found: {models}')
    roadmap_section = re.search(r'^### Development process roadmap.*?(?=^### Worked example)',
                                text, re.M | re.S)
    stages = re.findall(r'^\| ([1-6]) — ', roadmap_section.group(0) if roadmap_section else '', re.M)
    if stages != list('123456'):
        errors.append(f'Expected six development adoption stages 1–6, found: {stages}')
    if not re.search(r'^\| \*\*Coordinate\*\* \|', text, re.M):
        errors.append('Missing Coordinate capability')
    for heading in ['## 1. The one-page model', '## 7. Verification strategy',
                    '## 8. Agent autonomy', '## 15. Final operating standard',
                    '### Four development operating models',
                    '### Authoritative information ownership',
                    '### Issue lifecycle and task selection',
                    '### Verifying work-management and merge controls',
                    '### Development workflow acceptance scenarios',
                    '### Delegation, claim ownership and merge authority',
                    '### Session resumption and recovery',
                    '### Development process roadmap',
                    '### Worked example: Impromptu Speaking Coach handoff',
                    '### Four-dimensional maturity assessment',
                    '### Coordination readiness',
                    '### Sources and attribution', '### Version history']:
        if heading not in text:
            errors.append(f'Missing required section: {heading}')
    scenario_ids = re.findall(r'^\| (W\d{2}) \|', text, re.M)
    if scenario_ids != [f'W{n:02}' for n in range(1, 11)]:
        errors.append(f'Expected workflow scenarios W01–W10, found: {scenario_ids}')
    if '\x00' in text:
        errors.append('Unexpected NUL byte')
    if files is not None:
        for file in files:
            if not (ROOT / file).exists():
                errors.append(f'Missing required repository file: {file}')
    return errors


def main() -> int:
    required = ['README.md','AGENTS.md','CHANGELOG.md','CONTRIBUTING.md',
                'STATUS.md','docs/PUBLISHING.md','docs/decisions/0001-canonical-markdown.md',
                'docs/decisions/0003-integrated-development-operating-model.md',
                'docs/plans/v1.2-hybrid-development.md','docs/release-notes/v1.2.md',
                '.github/workflows/validate.yml']
    if not BOOK.is_file():
        print('ERROR: PLAYBOOK.md does not exist')
        return 1
    errors = validate(BOOK.read_text(encoding='utf-8'), required)
    if errors:
        for error in errors:
            print(f'ERROR: {error}')
        return 1
    print(f'PASS: canonical v{EDITION} playbook, required sections, nine phases, Templates A–R, workflow scenarios and repository files')
    return 0

if __name__ == '__main__':
    sys.exit(main())
