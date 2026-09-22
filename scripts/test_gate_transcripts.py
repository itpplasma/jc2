#!/usr/bin/env python3
"""Checker transcripts must retain early diagnostics even on noisy failures."""
import shlex
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import gate


class GateTranscripts(unittest.TestCase):
    def test_noisy_failed_checker_keeps_complete_disk_transcript(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            checker = root / 'checker.py'
            checker.write_text(
                "import sys\n"
                "print('EARLY DIAGNOSTIC')\n"
                "print('x' * 25000)\n"
                "print('FINAL DIAGNOSTIC', file=sys.stderr)\n"
                "sys.exit(7)\n"
            )
            entry = {'cwd': directory, 'command': [
                f'{shlex.quote(sys.executable)} {shlex.quote(str(checker))}']}
            with patch.object(gate, 'LOG_DIR', root / 'logs'):
                status, _, _ = gate.run_entry('noisy-failure', entry, 10)
            transcript = (root / 'logs' / 'noisy-failure.log').read_text()
        self.assertEqual(status, 'FAIL')
        self.assertIn('EARLY DIAGNOSTIC\n', transcript)
        self.assertIn('x' * 25000 + '\n', transcript)
        self.assertIn('FINAL DIAGNOSTIC\n', transcript)


if __name__ == '__main__':
    unittest.main()
