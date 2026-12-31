"""Basic guardrails for playbook structure and one-source-of-truth policy."""
import importlib.util
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

spec = importlib.util.spec_from_file_location('validate_playbook', ROOT / 'scripts' / 'validate_playbook.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class PlaybookTests(unittest.TestCase):
    def test_actual_playbook_passes(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        self.assertEqual([], validator.validate(content))

    def test_missing_template_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('## Template N —', '## Appendix N —', 1)
        self.assertTrue(any('Templates A–R' in x for x in validator.validate(altered)))

    def test_version_regression_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('**Version:** 1.4', '**Version:** 1.3', 1)
        self.assertTrue(any('not v1.4' in x for x in validator.validate(altered)))

    def test_missing_new_template_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('## Template R —', '## Appendix R —', 1)
        self.assertTrue(any('Templates A–R' in x for x in validator.validate(altered)))

    def test_missing_continuity_section_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('### Session resumption and recovery',
                                  '### Session notes', 1)
        self.assertTrue(any('Session resumption and recovery' in x
                            for x in validator.validate(altered)))

    def test_missing_workflow_phase_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('| **4. Plan** |', '| Plan |', 1)
        self.assertTrue(any('nine development phases' in x
                            for x in validator.validate(altered)))

    def test_missing_workflow_case_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('| W07 |', '| removed |', 1)
        self.assertTrue(any('W01–W10' in x for x in validator.validate(altered)))

    def test_duplicate_template_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content + '\n## Template R — duplicate\n'
        self.assertTrue(any('Templates A–R' in x for x in validator.validate(altered)))

    def test_missing_scale_it_addon_is_caught(self):
        # Replaces the v1.2 six-stage check: stages 4-6 are now Scale it add-ons.
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('| 4c — Parallel and multi-agent work |', '| Missing |', 1)
        self.assertTrue(any('add-ons 4a–4c' in x for x in validator.validate(altered)))

    def test_missing_stay_here_column_in_playbook_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('| Move up when | Stay here if |', '| Move up when | Notes |', 1)
        self.assertTrue(any('Stay here if' in x for x in validator.validate(altered)))

    def test_missing_coordinate_capability_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('| **Coordinate** |', '| Missing |', 1)
        self.assertTrue(any('Missing Coordinate' in x for x in validator.validate(altered)))

    def test_no_published_binaries_are_tracked(self):
        # Works in checkout; if not a git repo, only check directory rule.
        try:
            output = subprocess.check_output(['git','ls-files','--cached'],cwd=ROOT,text=True)
        except (OSError,subprocess.CalledProcessError):
            return
        tracked = [x for x in output.splitlines() if x.lower().endswith(('.docx','.pdf'))]
        self.assertEqual([], tracked)


def make_v13() -> str:
    """A minimal synthetic document, labelled with the current edition (v1.4),
    that satisfies the v1.3 structural contract.

    It is not the playbook: it holds only the structure the validator checks,
    padded to pass the length check. Negative tests remove one piece at a time.
    """
    pad = ('Filler text for structural tests only. ' * 80 + '\n\n')
    phases = ['Prepare', 'Understand', 'Example-map', 'Specify', 'Plan', 'Build',
              'Verify', 'Review and release', 'Learn and hand off']
    sec = {n: f'## {n}. Section {n}' for n in range(1, 16)}
    sec[1] = '## 1. The one-page model'
    sec[7] = '## 7. Verification strategy: evidence at multiple levels'
    sec[8] = '## 8. Agent autonomy, permissions, and safe release'
    sec[15] = '## 15. Final operating standard'
    sec[5] = '## 5. The development workflow: 9 phases with quality gates'
    out = ['# AI-Assisted Software Development\n', '**Version:** 1.4\n', pad,
           '# Part I — The operating framework\n',
           sec[1], '| **Coordinate** | Which work is ready? | Tracker |',
           '### Non-negotiables', pad,
           '### Four development operating models',
           '| Model | For | What you set up | Move up when | Stay here if |',
           '| --- | --- | --- | --- | --- |',
           '| 1 — Try it (AI-first) | a | b | c | d |',
           '| 2 — Keep it (lightweight tracking) | a | b | c | d |',
           '| 3 — Grow it (integrated hybrid) | a | b | c | d |',
           '| 4 — Scale it (highly automated hybrid) | a | b | c | d |',
           '| 4a — Workflow automation | a | b | c | d |',
           '| 4b — Bounded autonomous agents | a | b | c | d |',
           '| 4c — Parallel and multi-agent work | a | b | c | d |',
           sec[2], '### Authoritative information ownership', pad,
           sec[3], sec[4], sec[5]]
    out += [f'| **{i}. {name}** | owner | agent | gate |' for i, name in enumerate(phases)]
    out += [sec[6], sec[7], '### Verifying work-management and merge controls', pad,
            sec[8], '### Delegation, claim ownership and merge authority',
            '### Four-dimensional maturity assessment', pad,
            sec[9], '### Session resumption and recovery', pad, sec[10],
            '# Part II — Adoption guide and practical reference\n',
            sec[11], sec[12], sec[13], '| Area | Question |', '| --- | --- |',
            '| Purpose | Can an agent explain the outcome? |',
            '| Coordination | Can a fresh session resume its own task? |',
            sec[14], sec[15], '### Sources and attribution', '### Version history', pad,
            '# Appendix A — Scaling to parallel work\n',
            '### Issue lifecycle and task selection', '### Tracker outage and reconciliation',
            '### Development workflow acceptance scenarios', pad,
            '# Appendix B — Copy-ready templates\n']
    for letter in 'ABCDEFGHIJKLMNOPQR':
        out.append(f'## Template {letter} — Template {letter}')
        if letter == 'R':
            out += [f'| W{n:02} | given | expected |' for n in range(1, 11)]
    out += ['# Appendix C — Worked examples\n',
            '### Worked example: tracked product handoff', pad]
    return '\n'.join(out) + '\n'


class V13ContractTests(unittest.TestCase):
    """Checks for the v1.3 contract (ADR 0004) against a small synthetic document,
    so each rule can be tested in isolation from the real playbook."""

    def errors(self, text):
        return validator.validate(text)

    def test_synthetic_v13_passes(self):
        self.assertEqual([], self.errors(make_v13()))

    def test_unknown_edition_is_caught(self):
        altered = make_v13().replace('**Version:** 1.4', '**Version:** 1.5', 1)
        self.assertTrue(any('not v1.4' in x for x in self.errors(altered)))

    def test_missing_stay_here_column_is_caught(self):
        altered = make_v13().replace('| Stay here if |', '| Notes |', 1)
        self.assertTrue(any('Stay here if' in x for x in self.errors(altered)))

    def test_missing_move_up_column_is_caught(self):
        altered = make_v13().replace('| Move up when |', '| Notes |', 1)
        self.assertTrue(any('Move up when' in x for x in self.errors(altered)))

    def test_missing_scale_it_addon_is_caught(self):
        altered = make_v13().replace('| 4b — ', '| 4x — ', 1)
        self.assertTrue(any('add-ons 4a–4c' in x for x in self.errors(altered)))

    def test_missing_model_is_caught(self):
        altered = make_v13().replace('| 3 — Grow it', '| Grow it', 1)
        self.assertTrue(any('four development models' in x for x in self.errors(altered)))

    def test_divisions_out_of_order_are_caught(self):
        text = make_v13()
        altered = (text.replace('# Appendix A — Scaling to parallel work', '# TMP', 1)
                       .replace('# Appendix C — Worked examples', '# Appendix A — Scaling to parallel work', 1)
                       .replace('# TMP', '# Appendix C — Worked examples', 1))
        self.assertTrue(any('v1.3 divisions' in x for x in self.errors(altered)))

    def test_coordination_detail_in_core_is_caught(self):
        text = make_v13().replace('### Issue lifecycle and task selection\n', '', 1)
        altered = text.replace('### Non-negotiables', '### Non-negotiables\n### Issue lifecycle and task selection', 1)
        self.assertTrue(any('Appendix A: ### Issue lifecycle' in x for x in self.errors(altered)))

    def test_core_section_moved_to_appendix_is_caught(self):
        text = make_v13().replace('### Session resumption and recovery\n', '', 1)
        altered = text.replace('### Tracker outage and reconciliation',
                               '### Tracker outage and reconciliation\n### Session resumption and recovery', 1)
        self.assertTrue(any('core section: ### Session resumption' in x for x in self.errors(altered)))

    def test_missing_non_negotiables_is_caught(self):
        altered = make_v13().replace('### Non-negotiables', '### Rules', 1)
        self.assertTrue(any('Non-negotiables' in x for x in self.errors(altered)))

    def test_template_outside_appendix_b_is_caught(self):
        text = make_v13().replace('## Template F — Template F\n', '', 1)
        altered = text.replace('### Non-negotiables', '### Non-negotiables\n## Template F — Template F', 1)
        self.assertTrue(any('Appendix B' in x for x in self.errors(altered)))

    def test_missing_coordination_scorecard_row_is_caught(self):
        altered = make_v13().replace('| Coordination |', '| Continuity |', 1)
        self.assertTrue(any('Coordination row' in x for x in self.errors(altered)))

    def test_worked_example_outside_appendix_c_is_caught(self):
        heading = '### Worked example: tracked product handoff'
        text = make_v13().replace(heading + '\n', '', 1)
        altered = text.replace('### Version history', '### Version history\n' + heading, 1)
        self.assertTrue(any('Appendix C' in x for x in self.errors(altered)))

if __name__ == '__main__':
    unittest.main()
