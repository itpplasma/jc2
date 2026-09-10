#!/usr/bin/env python3
"""
collect_results.py -- parse the Singular/M2 logs in logs/*.log produced by
running sector_<name>_<orig|hat>_<std|A|B>.sing (each via run_capped.sh,
which wraps `ulimit -v <memKB>; /usr/bin/time -v timeout <sec> Singular -q
...`) and the two M2 cross-check scripts sector_1_3_2_3_{orig,hat}_std.m2,
and assemble evidence.json: per-ideal, per-grading wall-clock time, memory
ceiling used, exit status classification (finished / TIMEOUT / OUT_OF_MEMORY
/ CRASH), Groebner basis size and unit-ideal verdict when a computation
actually finished -- together with sha256 hashes of every script and log,
and the sympy-level construction/validation data from build_summary.json.

Run with no arguments from this directory after the Singular/M2 batches
have finished (or been deliberately stopped -- see report.md for the exact
per-ideal timeline and the memory-safety reasons some were capped or
killed).
"""
import glob
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

# (memKB cap, timeout sec) used for each grading/ideal, for the record.
# std grading: first attempted uncapped (see report.md "round 1"), then
# with a 6GB/600s cap (round 2). A/B gradings: 6GB cap, 180-240s.
RUN_BUDGETS = {
    'std': {'mem_cap_kb': 6_000_000, 'timeout_sec': 600},
    'A': {'mem_cap_kb': 6_000_000, 'timeout_sec': 180},
    'B': {'mem_cap_kb': 6_000_000, 'timeout_sec': 180},  # 240 for round 2 sectors
}


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


def classify(text, exit_code):
    if 'no more memory' in text or 'halt 14' in text:
        return 'OUT_OF_MEMORY_CLEAN'
    if 'bad_alloc' in text or 'Segment fault' in text or 'signal 6' in text:
        return 'CRASH_LIKELY_MEMORY'
    if exit_code == 124:
        return 'TIMEOUT'
    if exit_code == 137:
        return 'KILLED_SIGKILL'
    if 'RESULT_' in text and '_BEGIN===' in text and exit_code == 0:
        return 'FINISHED'
    if exit_code == 0:
        return 'FINISHED_NO_RESULT_BLOCK'
    return f'OTHER_EXIT_{exit_code}'


def parse_singular_log(path, grading):
    text = open(path, errors='replace').read()
    result = {}
    m = re.search(r'Elapsed \(wall clock\) time.*?: (\S+)', text)
    result['wall_clock'] = m.group(1) if m else None
    m = re.search(r'Maximum resident set size \(kbytes\): (\d+)', text)
    result['max_rss_kb'] = int(m.group(1)) if m else None
    m = re.search(r'User time \(seconds\): (\S+)', text)
    result['user_time_sec'] = float(m.group(1)) if m else None
    m = re.search(r'EXIT:(\d+)', text)
    exitcode = int(m.group(1)) if m else None
    result['exit_code'] = exitcode
    result['status'] = classify(text, exitcode)

    beg = f'===RESULT_{grading}_BEGIN==='
    end = f'===RESULT_{grading}_END==='
    if beg in text and end in text and result['status'] == 'FINISHED':
        block = text[text.index(beg) + len(beg):text.index(end)]
        result['reached_result_block'] = True
        for key in ('nvars', 'ngens_orig', f'gb_time_{grading}',
                    f'ngens_sb_{grading}', f'is_unit_ideal_{grading}',
                    f'dim_{grading}', f'mult_{grading}', f'hilb_{grading}'):
            mm = re.search(re.escape(key) + r':\s*(.+)', block)
            if mm:
                val = mm.group(1).strip()
                if not val.startswith('`'):  # skip Singular error placeholders
                    result[key] = val
    else:
        result['reached_result_block'] = beg in text and end in text
    return result


def parse_m2_log(path):
    text = open(path, errors='replace').read()
    result = {}
    m = re.search(r'Elapsed \(wall clock\) time.*?: (\S+)', text)
    result['wall_clock'] = m.group(1) if m else None
    m = re.search(r'Maximum resident set size \(kbytes\): (\d+)', text)
    result['max_rss_kb'] = int(m.group(1)) if m else None
    m = re.search(r'EXIT:(\d+)', text)
    exitcode = int(m.group(1)) if m else None
    result['exit_code'] = exitcode
    result['status'] = ('TIMEOUT_OR_KILLED' if exitcode in (124, 137)
                         else ('FINISHED' if exitcode == 0 else f'OTHER_{exitcode}'))
    m = re.search(r'gbtime: (\S+)', text)
    if m:
        result['gb_time'] = m.group(1)
    m = re.search(r'is_unit\(dim==-1\): (\S+)', text)
    if m:
        result['is_unit_ideal'] = m.group(1)
    m = re.search(r'numgens G: (\S+)', text)
    if m:
        result['ngens_sb'] = m.group(1)
    return result


def main():
    with open(f'{HERE}/build_summary.json') as f:
        build_summary = json.load(f)

    evidence = {
        'note': (
            'Report-only experiment. No exclusion or non-existence claim '
            'about the Jacobian Conjecture is made or intended; all three '
            'sectors are toy-degree examples explicitly below published '
            'exclusion bounds (see report.md and '
            'research/resonance-regularity-reformulation-20260910/'
            'reformulation.md Section 4). Several Groebner basis attempts '
            'below were deliberately memory-capped (ulimit -v, 6 GB) and/or '
            'time-capped after an uncapped slimgb run on this shared '
            'machine grew to roughly 40 GB resident memory within 3 '
            'minutes and was killed to protect co-running processes; see '
            'report.md Section "Resource safety" for the exact timeline.'
        ),
        'hashes': {},
        'sectors': {},
    }

    for path in sorted(glob.glob(f'{HERE}/*.py') + glob.glob(f'{HERE}/*.sing')
                        + glob.glob(f'{HERE}/*.m2') + glob.glob(f'{HERE}/*.sh') + glob.glob(f'{HERE}/*.md')):
        evidence['hashes'][os.path.basename(path)] = sha256_of(path)
    for path in sorted(glob.glob(f'{HERE}/logs/*.log')):
        evidence['hashes'][f'logs/{os.path.basename(path)}'] = sha256_of(path)

    for name, s in build_summary['sectors'].items():
        evidence['sectors'][name] = dict(
            alpha=s['alpha'], beta=s['beta'], p=s['p'], q=s['q'],
            Delta=s['Delta'], n=s['n'], m=s['m'],
            build_time_sec=s['build_time_sec'],
            validation=s['validation'],
            orig=dict(num_vars=s['orig']['num_vars'],
                       num_gens=s['orig']['num_gens'], gradings={}),
            hat=dict(num_vars=s['hat']['num_vars'],
                      num_gens=s['hat']['num_gens'], gradings={}),
        )
        for ideal_label in ('orig', 'hat'):
            for grading in ('std', 'A', 'B'):
                log_path = f'{HERE}/logs/sector_{name}_{ideal_label}_{grading}.log'
                if os.path.exists(log_path) and os.path.getsize(log_path) > 0:
                    evidence['sectors'][name][ideal_label]['gradings'][grading] = \
                        parse_singular_log(log_path, grading)
                else:
                    evidence['sectors'][name][ideal_label]['gradings'][grading] = \
                        {'status': 'not attempted (resource budget; see report.md)'}

    # M2 cross-check (smallest sector only)
    evidence['m2_cross_check'] = {}
    for ideal_label in ('orig', 'hat'):
        log_path = f'{HERE}/logs/sector_1_3_2_3_{ideal_label}_std_m2.log'
        if os.path.exists(log_path):
            evidence['m2_cross_check'][ideal_label] = parse_m2_log(log_path)

    out_path = f'{HERE}/evidence.json'
    with open(out_path, 'w') as f:
        json.dump(evidence, f, indent=2, default=str)
    print(f'Wrote {out_path}')

    for name, s in evidence['sectors'].items():
        print(f"\n=== sector {name} ===")
        for ideal_label in ('orig', 'hat'):
            for grading in ('std', 'A', 'B'):
                g = s[ideal_label]['gradings'].get(grading, {})
                print(f"  {ideal_label} {grading}: status={g.get('status')} "
                      f"wall={g.get('wall_clock')} "
                      f"unit={g.get(f'is_unit_ideal_{grading}')}")


if __name__ == '__main__':
    main()
