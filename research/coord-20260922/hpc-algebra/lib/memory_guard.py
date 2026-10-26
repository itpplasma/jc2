#!/usr/bin/env python3
"""Terminate a batch shell's process tree if aggregate resident memory exceeds its budget."""
import argparse
import os
from pathlib import Path
import signal
import time


def processes():
    result = {}
    # Enumerate /proc once; reading a PID's stat can race with process exit.
    # A glob that traverses PID directories can raise before the read guard.
    for entry in Path('/proc').iterdir():
        if not entry.name.isdigit():
            continue
        try:
            fields = (entry / 'stat').read_text().rsplit(')', 1)[1].split()
            # stat fields 4, 22 and 24: parent PID, start ticks and resident pages.
            result[int(entry.name)] = (int(fields[1]), int(fields[19]), int(fields[21]), fields[0])
        except (OSError, ValueError, IndexError):
            continue
    return result


def members(table, root, known):
    live = {pid: start for pid, start in known.items()
            if pid in table and table[pid][1] == start}
    if root in table:
        live[root] = table[root][1]
    while True:
        children = {pid: row[1] for pid, row in table.items()
                    if row[0] in live and pid != os.getpid()}
        new = children.keys() - live.keys()
        if not new:
            return live
        live.update(children)


def terminate(table, root, known):
    victims = members(table, root, known)
    for sig in (signal.SIGTERM, signal.SIGKILL):
        # Children first; the watcher stays alive after the batch shell exits.
        for pid, start in sorted(victims.items(), key=lambda item: item[0] == root):
            current = processes().get(pid)
            if current is None or current[1] != start:
                continue
            try:
                os.kill(pid, sig)
            except ProcessLookupError:
                pass
        if sig == signal.SIGTERM:
            time.sleep(0.5)
    return victims


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pid', type=int, required=True)
    parser.add_argument('--mib', type=int, required=True)
    args = parser.parse_args()
    if args.mib <= 0:
        parser.error('positive memory budget required')
    table = processes()
    if args.pid not in table:
        return 0
    root_start = table[args.pid][1]
    known = {}
    page_size = os.sysconf('SC_PAGE_SIZE')
    peak = 0
    while True:
        table = processes()
        if (args.pid not in table or table[args.pid][1] != root_start
                or table[args.pid][3] in ('Z', 'X')):
            return 0
        known = members(table, args.pid, known)
        rss = sum(table[pid][2] * page_size for pid in known if pid in table)
        peak = max(peak, rss)
        if rss > args.mib * 1024 * 1024:
            print(f'JC2_MEMORY_LIMIT aggregate_rss_mib={rss // (1024 * 1024)} '
                  f'budget_mib={args.mib} root={args.pid}; no mathematical verdict', flush=True)
            terminate(table, args.pid, known)
            return 137
        time.sleep(0.2)


if __name__ == '__main__':
    raise SystemExit(main())
