"""Verify central policy checks and generated app bootstrap without policy copies."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent


class RulePolicyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        for name in ('AGENTS.md', 'README.md', '.github', 'docs', 'scripts'):
            source = ROOT / name
            target = self.repo / name
            if source.is_dir():
                shutil.copytree(source, target)
            else:
                shutil.copy2(source, target)
        common = ROOT / 'rules/common.md'
        if common.exists():
            (self.repo / 'rules').mkdir()
            shutil.copy2(common, self.repo / 'rules/common.md')

    def run_verify(self, repository):
        env = dict(os.environ, GITHUB_REPOSITORY=repository)
        return subprocess.run(
            [sys.executable, str(self.repo / 'scripts/verify.py')],
            env=env, capture_output=True, text=True, check=False,
        )

    def test_central_missing_policy_fails(self):
        policy = self.repo / 'rules/common.md'
        policy.unlink(missing_ok=True)
        result = self.run_verify('mytysoldier/ai-dev-template')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('rules/common.md: file missing', result.stderr)

    def test_generated_app_without_policy_copy_succeeds(self):
        policy = self.repo / 'rules/common.md'
        policy.unlink(missing_ok=True)
        result = self.run_verify('mytysoldier/example-app')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_loader_fails(self):
        (self.repo / 'AGENTS.md').write_text('# Missing loader\n', encoding='utf-8')
        result = self.run_verify('mytysoldier/example-app')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('missing rule loader marker', result.stderr)
