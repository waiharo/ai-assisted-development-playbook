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
# Transitional: v1.2 is the approved edition; v1.3 is the planned simplified edition
# (docs/plans/simplification-proposal.md, ADR 0004). Each edition is checked by its own
# contract. Drop '1.2' from EDITIONS when the v1.3 content PR lands.
EDITIONS = ('1.2', '1.3')
TEMPLATES = list('ABCDEFGHIJKLMNOPQR')


def validate(text: str, files: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    if len(text) < 25000:
        errors.append('PLAYBOOK.md appears unexpectedly short')
    if not text.startswith('# AI-Assisted Software Development\n'):
        errors.append('Unexpected playbook title')
    versions = re.findall(r'^\*\*Version:\*\* ([0-9]+\.[0-9]+)\s*$', text, re.M)
    edition = versions[0] if len(versions) == 1 else None
    if edition not in EDITIONS:
        errors.append('Canonical PLAYBOOK.md is not ' + ' or '.join(f'v{e}' for e in EDITIONS))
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
    if not re.search(r'^\| \*\*Coordinate\*\* \|', text, re.M):
        errors.append('Missing Coordinate capability')
    if edition == '1.3':
        errors.extend(_validate_v13(text, model_section.group(0) if model_section else ''))
    else:
        errors.extend(_validate_v12(text))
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


def _validate_v12(text: str) -> list[str]:
    """The approved v1.2 contract, unchanged."""
    errors: list[str] = []
    parts = [m.group(1) for m in re.finditer(r'^# Part (I|II|III)\b', text, re.M)]
    if parts != ['I', 'II', 'III']:
        errors.append(f'Expected Parts I, II and III, found: {parts}')
    roadmap_section = re.search(r'^### Development process roadmap.*?(?=^### Worked example)',
                                text, re.M | re.S)
    stages = re.findall(r'^\| ([1-6]) — ', roadmap_section.group(0) if roadmap_section else '', re.M)
    if stages != list('123456'):
        errors.append(f'Expected six development adoption stages 1–6, found: {stages}')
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
    return errors


V13_DIVISIONS = ['Part I — The operating framework',
                 'Part II — Adoption guide and practical reference',
                 'Appendix A — Scaling to parallel work',
                 'Appendix B — Copy-ready templates',
                 'Appendix C — Worked examples']
# Headings that must sit in the core (Parts I–II), in a given appendix, or anywhere.
V13_CORE = ['## 1. The one-page model', '## 7. Verification strategy',
            '## 8. Agent autonomy', '## 15. Final operating standard',
            '### Non-negotiables',
            '### Four development operating models',
            '### Authoritative information ownership',
            '### Verifying work-management and merge controls',
            '### Delegation, claim ownership and merge authority',
            '### Session resumption and recovery',
            '### Four-dimensional maturity assessment']
V13_APPENDIX = {'A': ['### Issue lifecycle and task selection',
                      '### Tracker outage and reconciliation',
                      '### Development workflow acceptance scenarios'],
                'C': ['### Worked example: Impromptu Speaking Coach handoff']}
V13_ANYWHERE = ['### Sources and attribution', '### Version history']


def _division_spans(text: str) -> dict[str, tuple[int, int]]:
    marks = [(m.start(), m.group(1)) for m in
             re.finditer(r'^# (Part I|Part II|Appendix A|Appendix B|Appendix C)\b', text, re.M)]
    spans = {}
    for i, (start, name) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        spans[name] = (start, end)
    return spans


def _validate_v13(text: str, model_section: str) -> list[str]:
    """The v1.3 contract from ADR 0004 and the simplification plan."""
    errors: list[str] = []
    divisions = re.findall(r'^# ((?:Part|Appendix) .+?)\s*$', text, re.M)
    if divisions != V13_DIVISIONS:
        errors.append(f'Expected v1.3 divisions {V13_DIVISIONS}, found: {divisions}')
    spans = _division_spans(text)
    core_end = spans.get('Appendix A', (len(text), len(text)))[0]
    core = text[:core_end]
    for heading in V13_CORE:
        if heading not in core:
            errors.append(f'Missing required core section: {heading}')
    for letter, headings in V13_APPENDIX.items():
        start, end = spans.get(f'Appendix {letter}', (0, 0))
        for heading in headings:
            if heading not in text[start:end]:
                errors.append(f'Missing required section in Appendix {letter}: {heading}')
    for heading in V13_ANYWHERE:
        if heading not in text:
            errors.append(f'Missing required section: {heading}')
    start, end = spans.get('Appendix B', (0, 0))
    in_b = re.findall(r'^## Template ([A-Z])\s*[—-]', text[start:end], re.M)
    if in_b != TEMPLATES:
        errors.append(f'Expected Templates A–R in Appendix B, found there: {in_b}')
    # Table format the v1.3 checks rely on (see CONTRIBUTING.md once v1.3 lands):
    # the operating models table header row starts with "| Model |" and includes
    # "Move up when" and "Stay here if" columns; model rows start "| 1 — ", and
    # Scale it add-on rows start "| 4a — ", "| 4b — ", "| 4c — " (em dash, spaces).
    # Reformatting the table without updating these checks will fail validation.
    header = re.search(r'^\| Model \|.*$', model_section, re.M)
    for column in ('Move up when', 'Stay here if'):
        if not header or column not in header.group(0):
            errors.append(f'Operating models table lacks a "{column}" column')
    addons = re.findall(r'^\| (4[a-z]) — ', model_section, re.M)
    if addons != ['4a', '4b', '4c']:
        errors.append(f'Expected Scale it add-ons 4a–4c, found: {addons}')
    scorecard = re.search(r'^## 13\. .*?(?=^## 14\.)', text, re.M | re.S)
    if not scorecard or not re.search(r'^\| Coordination', scorecard.group(0), re.M):
        errors.append('Readiness scorecard lacks a Coordination row')
    return errors


def main() -> int:
    required = ['README.md','AGENTS.md','CHANGELOG.md','CONTRIBUTING.md',
                'STATUS.md','docs/PUBLISHING.md','docs/decisions/0001-canonical-markdown.md',
                'docs/decisions/0003-integrated-development-operating-model.md',
                'docs/decisions/0004-plain-language-operating-models.md',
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
    edition = re.findall(r'^\*\*Version:\*\* ([0-9]+\.[0-9]+)', BOOK.read_text(encoding='utf-8'), re.M)[0]
    print(f'PASS: canonical v{edition} playbook, required sections, nine phases, Templates A–R, workflow scenarios and repository files')
    return 0

if __name__ == '__main__':
    sys.exit(main())
