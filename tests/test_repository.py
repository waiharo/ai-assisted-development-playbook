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
        altered = content.replace('**Version:** 1.2', '**Version:** 1.1', 1)
        self.assertTrue(any('not v1.2' in x for x in validator.validate(altered)))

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

    def test_missing_adoption_stage_is_caught(self):
        content = (ROOT/'PLAYBOOK.md').read_text(encoding='utf-8')
        altered = content.replace('| 6 — Multi-agent and portfolio coordination |',
                                  '| Missing |', 1)
        self.assertTrue(any('six development adoption stages' in x
                            for x in validator.validate(altered)))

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

if __name__ == '__main__':
    unittest.main()
