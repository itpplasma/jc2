"""Behavioral checks: actual allocations and child-process cleanup, no CAS needed."""
import os
from pathlib import Path
import subprocess
import time
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
LIMITS = ROOT / 'resource_limits.sh'


class MemoryLimits(unittest.TestCase):
    def run_shell(self, command, memory='100', cpus='1'):
        env = dict(os.environ, SLURM_JOB_ID='test')
        if cpus is None:
            env.pop('SLURM_CPUS_PER_TASK', None)
        else:
            env['SLURM_CPUS_PER_TASK'] = cpus
        env.pop('JC2_MEMORY_ROOT', None)
        env.pop('SLURM_MEM_PER_NODE', None)
        if memory is not None:
            env['SLURM_MEM_PER_NODE'] = memory
        return subprocess.run(['bash', '-c', f'source "{LIMITS}" || exit $?; {command}'],
                              env=env, capture_output=True, text=True, timeout=15)

    def test_unrequested_memory_cannot_launch_work(self):
        result = self.run_shell('echo WORK_STARTED', memory=None)
        self.assertEqual(result.returncode, 64)
        self.assertNotIn('WORK_STARTED', result.stdout)

    def test_missing_cpu_reservation_cannot_launch_work(self):
        result = self.run_shell('echo WORK_STARTED', cpus=None)
        self.assertEqual(result.returncode, 64)
        self.assertNotIn('WORK_STARTED', result.stdout)

    def test_core_reservation_cannot_be_understated(self):
        result = self.run_shell('echo WORK_STARTED', memory='65536', cpus='1')
        self.assertEqual(result.returncode, 64)
        self.assertNotIn('WORK_STARTED', result.stdout)

    def test_small_allocation_and_exit_status(self):
        result = self.run_shell("python3 -c 'a=bytearray(1024*1024); print(len(a)); exit(7)'")
        self.assertEqual(result.returncode, 7)
        self.assertIn('1048576', result.stdout)

    def test_kernel_limit_refuses_large_allocation(self):
        result = self.run_shell("python3 -c 'a=bytearray(200*1024*1024)'")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('MemoryError', result.stderr)

    def test_aggregate_limit_stops_children_that_fit_individually(self):
        command = "for i in 1 2 3; do python3 -c 'import os,time; a=bytearray(35*1024*1024); print(\"child:\"+str(os.getpid()),flush=True); time.sleep(10)' & done; wait"
        result = self.run_shell(command)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('JC2_MEMORY_LIMIT aggregate_rss_mib=', result.stderr)
        pids = [int(line.split(':')[1]) for line in result.stdout.splitlines() if line.startswith('child:')]
        self.assertEqual(len(pids), 3)
        for pid in pids:
            path = Path(f'/proc/{pid}/stat')
            if path.exists():
                self.assertIn(path.read_text().rsplit(')', 1)[1].split()[0], ('Z', 'X'))


if __name__ == '__main__':
    unittest.main()
