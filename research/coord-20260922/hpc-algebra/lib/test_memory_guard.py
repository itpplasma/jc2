"""Independent proc records and deterministic disappearing-process regressions."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('guard', Path(__file__).with_name('memory_guard.py'))
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


def record(pid, parent, start, rss, name='worker (with) parentheses'):
    fields = ['S', str(parent)] + ['0'] * 17 + [str(start), '0', str(rss)]
    return f'{pid} ({name}) ' + ' '.join(fields)


class ProcEntry:
    def __init__(self, name, value):
        self.name, self.value = name, value
        self.parent = self

    def __truediv__(self, child):
        if child != 'stat':
            raise AssertionError(child)
        return self

    def read_text(self):
        if isinstance(self.value, BaseException):
            raise self.value
        return self.value


class ProcRoot:
    def __init__(self, entries):
        self.entries = entries

    def iterdir(self):
        yield from self.entries

    def glob(self, pattern):
        # Simulate pathlib's traversal stat racing before it yields a path.
        for entry in self.entries:
            if not entry.name.isdigit():
                continue
            if isinstance(entry.value, OSError):
                raise entry.value
            yield entry


class MemoryGuard(unittest.TestCase):
    def test_vanished_process_does_not_hide_live_processes(self):
        for error in (FileNotFoundError('gone'), ProcessLookupError('gone')):
            with self.subTest(error=type(error).__name__):
                root = ProcRoot([ProcEntry('41', record(41, 1, 101, 7)),
                                 ProcEntry('42', error), ProcEntry('self', 'ignored'),
                                 ProcEntry('44', 'malformed'),
                                 ProcEntry('43', record(43, 41, 103, 11))])
                with patch.object(guard, 'Path', return_value=root):
                    table = guard.processes()
                self.assertEqual(table, {41: (1, 101, 7, 'S'), 43: (41, 103, 11, 'S')})
                tree = guard.members(table, 41, {})
                self.assertEqual(tree, {41: 101, 43: 103})
                self.assertEqual(sum(table[pid][2] for pid in tree), 18)

    def test_root_enumeration_error_is_not_a_normal_exit(self):
        class UnreadableProc(ProcRoot):
            def iterdir(self):
                raise PermissionError('proc root')
        with patch.object(guard, 'Path', return_value=UnreadableProc([])):
            with self.assertRaises(PermissionError):
                guard.processes()

    def test_reused_pid_is_not_retained_as_a_descendant(self):
        self.assertEqual(guard.members({41: (1, 101, 7, 'S'),
                                       43: (1, 999, 11, 'S')},
                                      41, {43: 103}), {41: 101})

    def test_bounded_real_process_churn(self):
        proc = subprocess.Popen([sys.executable, '-c',
            'import subprocess; [subprocess.run(["true"], check=True) for _ in range(100)]'])
        try:
            for _ in range(100):
                table = guard.processes()
                self.assertIn(__import__('os').getpid(), table)
            self.assertEqual(proc.wait(timeout=10), 0)
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait()


if __name__ == '__main__':
    unittest.main()
