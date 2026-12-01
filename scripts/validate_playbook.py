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


def validate(text: str, files: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    if len(text) < 25000:
        errors.append('PLAYBOOK.md appears unexpectedly short')
    if not text.startswith('# AI-Assisted Software Development\n'):
        errors.append('Unexpected playbook title')
    if not re.search(r'^\*\*Version:\*\* 1\.1\b', text, re.M):
        errors.append('Canonical PLAYBOOK.md is not v1.1')
    parts = [m.group(1) for m in re.finditer(r'^# Part (I|II|III)\b', text, re.M)]
    if parts != ['I', 'II', 'III']:
        errors.append(f'Expected Parts I, II and III, found: {parts}')
    letters = re.findall(r'^## Template ([A-Z])\s*[—-]', text, re.M)
    expected = list('ABCDEFGHIJKLMN')
    if letters != expected:
        errors.append(f'Expected exactly Templates A–N in order, found: {letters}')
    for heading in ['## 1. The one-page model', '## 7. Verification strategy',
                    '## 8. Agent autonomy', '## 15. Final operating standard',
                    '### Sources and attribution', '### Version history']:
        if heading not in text:
            errors.append(f'Missing required section: {heading}')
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
                '.github/workflows/validate.yml']
    if not BOOK.is_file():
        print('ERROR: PLAYBOOK.md does not exist')
        return 1
    errors = validate(BOOK.read_text(encoding='utf-8'), required)
    if errors:
        for error in errors:
            print(f'ERROR: {error}')
        return 1
    print('PASS: canonical v1.1 playbook, required sections, Templates A–N and repository files')
    return 0

if __name__ == '__main__':
    sys.exit(main())
