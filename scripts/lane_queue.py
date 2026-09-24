"""Read-only, source-scoped 7x7 dispatch plans. This module launches no agents."""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any
import yaml

OPEN = {'open', 'narrowed'}
LANE_STATES = {'available', 'near_wall', 'exhausted', 'closed', 'parked'}
JOB_STATES = OPEN | {'blocked', 'done', 'retired'}


def relative_path(root: Path, name: str) -> Path:
    p = Path(name)
    if p.is_absolute() or '..' in p.parts or '\\' in name:
        raise ValueError('Expected a repository-relative path: ' + name)
    p = root / p
    if not p.resolve().is_relative_to(root.resolve()):
        raise ValueError('Queue path escapes repository: ' + name)
    return p


def load_yaml(path: Path) -> dict:
    class UniqueLoader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            self.flatten_mapping(node)
            result = {}
            for k, v in node.value:
                key = self.construct_object(k, deep=deep)
                if key in result:
                    raise ValueError(f'Duplicate YAML key {key!r} in {path}:{k.start_mark.line + 1}')
                result[key] = self.construct_object(v, deep=deep)
            return result
    data = yaml.load(path.read_text(encoding='utf-8'), Loader=UniqueLoader)
    if not isinstance(data, dict):
        raise ValueError('Queue document must be a mapping: ' + str(path))
    return data


class LaneQueue:
    def __init__(self, state):
        self.state, self.repo = state, state.repo
        self.policy = state.queue.get('execution', {})
        if self.policy.get('mode') != 'lane-depth':
            raise ValueError('PLAN has no lane-depth execution policy')
        self.bank = load_yaml(relative_path(self.repo, self.policy['bank']))
        self.lanes, self.jobs = {}, {}
        for lane_id, path in self.bank['lanes'].items():
            lane = load_yaml(relative_path(self.repo, path))
            if lane.get('id') != lane_id:
                raise ValueError('Lane ID/path mismatch: ' + lane_id)
            self.lanes[lane_id] = lane
            for package in lane['packages']:
                for short_id, raw in package['jobs'].items():
                    job = {'task': raw} if isinstance(raw, str) else dict(raw)
                    parts = (lane_id, package['id'], str(short_id))
                    if any(not x or '/' in x or '\\' in x or x in {'.', '..'} for x in parts):
                        raise ValueError('Unsafe execution ID: ' + repr(parts))
                    key = '/'.join(parts)
                    if key in self.jobs:
                        raise ValueError('Duplicate job: ' + key)
                    job.update(id=key, lane=lane_id, package=package['id'])
                    job.setdefault('state', 'open')
                    job['output'] = self.bank['output_prefix'].rstrip('/') + '/' + key
                    job['_package'], job['_lane'] = package, lane
                    self.jobs[key] = job
        self.order = list(self.policy['lane_order'])
        self.primary = self.policy['primary']
        if len(set(self.order)) != len(self.order) or set(self.order) != set(self.lanes):
            raise ValueError('PLAN lane_order must list every registered lane exactly once')
        if self.primary not in self.lanes:
            raise ValueError('Primary lane is unregistered')
        self.order = [self.primary] + [x for x in self.order if x != self.primary]

    def graph_allocations(self):
        active = list(dict.fromkeys(self.lanes[self.primary]['parents']))
        reserve = list(dict.fromkeys(n for lane in self.order[1:]
                                    for n in self.lanes[lane]['parents'] if n not in active))
        return {'active': active, 'reserve': reserve}

    def gates(self, job):
        p = job['_package']
        gates = list(p.get('requires', [])) + list(job.get('requires', []))
        if p.get('role') == 'application':
            gates += list(self.state.get(p['consumer']).get('start_requires', []))
        return list(dict.fromkeys(gates))

    def readiness(self, job):
        reasons = []
        lane_state = job['_lane'].get('state', 'available')
        if lane_state in {'closed', 'exhausted', 'parked'}:
            reasons.append('lane:' + lane_state)
        if job['state'] not in OPEN:
            reasons.append('job:' + job['state'])
        for gate in self.gates(job):
            if not self.state.accepted(gate):
                reasons.append('gate:' + gate)
        for before in job.get('after', []):
            if before not in self.jobs or self.jobs[before]['state'] != 'done':
                reasons.append('after:' + before)
        for covered in job.get('covered_by', []):
            if self.state.accepted(covered):
                reasons.append('covered:' + covered)
        return {'id': job['id'], 'lane': job['lane'], 'package': job['package'],
                'runnable': not reasons, 'blocked_by': reasons,
                'state': job['state'], 'output': job['output']}

    def ready(self, include_reserve=True):
        order = self.order if include_reserve else [self.primary]
        return [self.readiness(j) for lane in order for j in self.jobs.values() if j['lane'] == lane]

    def capsule(self, key):
        if key not in self.jobs:
            raise ValueError('Unknown execution job: ' + key)
        job = self.jobs[key]
        p, lane = job['_package'], job['_lane']
        refs = list(dict.fromkeys(lane['parents'] + p.get('inputs', []) + [p['consumer']]))
        return {'job': {k: v for k, v in job.items() if not k.startswith('_')},
                'lane_scope': lane['scope'], 'baseline': lane['baseline'],
                'package': {**{k: v for k, v in p.items() if k != 'jobs'},
                            'boundary': p.get('boundary', lane['boundary'])},
                'contract': self.bank['contract'], 'readiness': self.readiness(job),
                'refill_evidence_pin': self.bank['evidence_ref'],
                'current_graph_context': [self.state.compact(k) for k in refs],
                'instruction': 'Reconcile newer scoped evidence first; subtract completed work, freeze exact inputs at dispatch, then execute only this capsule. No parent promotion without independent scope-matched review.'}

    def validate(self):
        errors, tasks, outputs = [], {}, set()
        if self.policy.get('leads') != 7 or self.policy.get('children_per_lead') != 7:
            errors.append('Standard policy must target seven leads and seven children per lead')
        if self.policy.get('model') != 'Luna':
            errors.append('Execution model must be Luna')
        for lid, lane in self.lanes.items():
            if lane.get('state', 'available') not in LANE_STATES:
                errors.append(lid + ': invalid lifecycle state')
            relative_path(self.repo, self.bank['output_prefix'])
            if len(lane.get('packages', [])) < 7:
                errors.append(lid + ': fewer than seven lead packages')
            for field in ('scope', 'baseline', 'parents', 'boundary'):
                if not lane.get(field): errors.append(lid + ': missing ' + field)
            pids = set()
            for p in lane.get('packages', []):
                if p['id'] in pids: errors.append(lid + ': duplicate package ' + p['id'])
                pids.add(p['id'])
                for field in ('target', 'consumer', 'falsifier', 'jobs'):
                    if not p.get(field): errors.append(lid + '/' + p['id'] + ': missing ' + field)
                if len(p.get('jobs', {})) < 7:
                    errors.append(lid + '/' + p['id'] + ': fewer than seven concrete jobs')
                for ref in lane['parents'] + p.get('inputs', []) + [p['consumer'], lane['goal']]:
                    try: self.state.get(ref)
                    except (ValueError, OSError) as e: errors.append(str(e))
            if lane.get('state') in {'near_wall', 'exhausted'}:
                receipt = lane.get('exhaustion', {})
                fields = ('residual', 'scope', 'sharpness_before', 'sharpness_after',
                          'information_removed', 'alternatives_checked', 'reopen', 'review', 'local_renewal_checked')
                if any(k not in receipt or receipt[k] in (None, '', [], {}) for k in fields):
                    errors.append(lid + ': incomplete exhaustion receipt')
                if any(receipt.get(k) not in {f'L{i}' for i in range(6)} for k in ('sharpness_before', 'sharpness_after')):
                    errors.append(lid + ': invalid exhaustion sharpness')
                if receipt.get('review') in (None, '', 'pending', 'none'):
                    errors.append(lid + ': exhaustion review is not complete')
                failures = receipt.get('failed_mechanisms', [])
                if len({f.get('mechanism') for f in failures if f.get('mechanism') and f.get('review') not in (None, '', 'pending') and f.get('repair')}) < 2:
                    errors.append(lid + ': exhaustion needs two distinct reviewed failures with repair')
        for key, j in self.jobs.items():
            if j['state'] not in JOB_STATES: errors.append(key + ': invalid job state')
            if not isinstance(j.get('task'), str) or len(j['task'].split()) < 8:
                errors.append(key + ': task is not a concrete work instruction')
            task = ' '.join(j.get('task', '').lower().split())
            if task in tasks: errors.append(key + ': duplicates task ' + tasks[task])
            tasks[task] = key
            if j['output'] in outputs: errors.append(key + ': output collision')
            outputs.add(j['output'])
            for gate in self.gates(j) + j.get('covered_by', []):
                try: self.state.get(gate)
                except (ValueError, OSError) as e: errors.append(str(e))
            for before in j.get('after', []):
                if before not in self.jobs: errors.append(key + ': unknown job prerequisite ' + before)
        visiting, visited = set(), set()
        def visit(key):
            if key in visiting: raise ValueError('Job dependency cycle: ' + key)
            if key in visited: return
            visiting.add(key)
            for dep in self.jobs[key].get('after', []):
                if dep in self.jobs: visit(dep)
            visiting.remove(key); visited.add(key)
        try:
            for key in self.jobs: visit(key)
        except ValueError as e: errors.append(str(e))
        paths = sorted(outputs)
        for a, b in zip(paths, paths[1:]):
            if b.startswith(a + '/'): errors.append('Overlapping output ownership: ' + a + ', ' + b)
        return {'errors': errors, 'lanes': len(self.lanes), 'packages': sum(len(x['packages']) for x in self.lanes.values()),
                'jobs': len(self.jobs), 'proof_certificate': False, 'agents_launched': 0}

    def runtime(self, path=None):
        if path is None:
            return {'observed': False, 'running': [], 'caps': {}}
        r = json.loads(Path(path).read_text(encoding='utf-8'))
        t = datetime.fromisoformat(r['observed_at'].replace('Z', '+00:00'))
        if t.tzinfo is None or not -30 <= (datetime.now(timezone.utc) - t).total_seconds() <= 300:
            raise ValueError('Runtime observation must be timezone-aware and no more than five minutes old')
        if not isinstance(r.get('running'), list): raise ValueError('Runtime running must be a list')
        ids = [x['job'] for x in r['running']]
        if len(ids) != len(set(ids)): raise ValueError('Runtime lists the same job twice')
        for row in r['running']:
            if not row.get('lead') or not row.get('agent'):
                raise ValueError('Runtime jobs need observed lead and agent identifiers')
        for name, v in r.get('caps', {}).items():
            if name not in {'leads', 'children_per_lead', 'children_total'} or not isinstance(v, int) or isinstance(v, bool) or v < 0:
                raise ValueError('Invalid observed runtime cap')
        agents = [x['agent'] for x in r['running']]
        if len(agents) != len(set(agents)):
            raise ValueError('Runtime lists one agent on multiple simultaneous jobs')
        r['observed'] = True
        return r

    def dispatch(self, runtime=None, lane=None):
        r = runtime or self.runtime()
        caps = r.get('caps', {})
        leads = min(self.policy['leads'], caps.get('leads', self.policy['leads']))
        each = min(self.policy['children_per_lead'], caps.get('children_per_lead', self.policy['children_per_lead']))
        total = min(leads * each, caps.get('children_total', leads * each))
        running = r['running']
        busy = {x['job'] for x in running}
        occupied = Counter(x['lead'] for x in running)
        lead_ids = list(dict.fromkeys(x['lead'] for x in running))
        n = 1
        while len(lead_ids) < leads:
            name = 'luna-lead-' + str(n); n += 1
            if name not in lead_ids: lead_ids.append(name)
        available = [row for row in self.ready() if row['runnable'] and row['id'] not in busy
                     and (lane is None or row['lane'] == lane)]
        proposals, remaining = [], max(0, total - len(running))
        for lead in lead_ids[:leads]:
            slots = min(max(0, each - occupied[lead]), remaining)
            # Prefer the same package on an already occupied lead, within the lane priority.
            home = [self.jobs[x['job']]['package'] for x in running if x['lead'] == lead and x['job'] in self.jobs]
            if home and available:
                first_lane = available[0]['lane']
                available.sort(key=lambda x: (self.order.index(x['lane']),
                    0 if x['lane'] == first_lane and x['package'] in home else 1))
            selected, available = available[:slots], available[slots:]
            for row in selected:
                proposals.append({'lead': lead, 'job': row['id'], 'lane': row['lane'],
                                  'package': row['package'], 'model': 'Luna', 'output': row['output']})
            remaining -= len(selected)
        return {'primary': self.primary, 'target_children': 49,
                'runtime_observed': r['observed'], 'observed_running': len(running) if r['observed'] else None,
                'caps_observed': bool(caps), 'effective_child_ceiling': total,
                'proposed': proposals, 'proposed_count': len(proposals),
                'unfilled_slots': max(0, total - len(running) - len(proposals)),
                'spillover': dict(Counter(x['lane'] for x in proposals if x['lane'] != self.primary)),
                'agents_launched': 0,
                'warning': 'Read-only proposals, not agent execution. Preserve existing jobs, including legacy IDs; claim capsules atomically in the real harness before launch.'}

    def health(self, runtime=None):
        r = runtime or self.runtime()
        rows = self.ready()
        lanes = []
        for lid in self.order:
            xs = [x for x in rows if x['lane'] == lid]
            lanes.append({'lane': lid, 'state': self.lanes[lid].get('state', 'available'),
                          'packages': len(self.lanes[lid]['packages']), 'jobs': len(xs),
                          'ready': sum(x['runnable'] for x in xs), 'not_ready': sum(not x['runnable'] for x in xs)})
        viable = [v for v in self.lanes.values() if v.get('state', 'available') not in {'closed', 'parked'}]
        all_near = bool(viable) and all(v.get('state') in {'near_wall', 'exhausted'} and
                   v.get('exhaustion', {}).get('local_renewal_checked') is True for v in viable)
        d = self.dispatch(r)
        productive = any(x.get('productive', True) for x in r['running'])
        automatic = bool(r['observed'] and all_near and d['unfilled_slots'] and not productive and not self.validate()['errors'])
        return {'lanes': lanes, 'total_jobs': len(self.jobs), 'primary': self.primary,
                'automatic_astra_replenishment': automatic,
                'runtime_observed': r['observed'], 'all_viable_lanes_near_wall': all_near,
                'reason': 'Explicit user requests authorize replenishment independently. Automatic discovery needs portfolio-wide reviewed exhaustion, failed local renewal/spillover, spare actual capacity and no productive in-flight job.',
                'agents_launched': 0}


def main(state, argv):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo'); p.add_argument('--graph')
    p.add_argument('--lane'); p.add_argument('--job'); p.add_argument('--runtime', type=Path)
    for flag in ('jobs', 'dispatch', 'queue-health', 'queue-validate', 'summary', 'ready', 'parallel', 'replenish', 'validate'):
        p.add_argument('--' + flag, action='store_true')
    a = p.parse_args(argv)
    q = state.lane_queue
    if a.lane and a.lane not in q.lanes: raise ValueError('Unknown lane: ' + a.lane)
    checks = q.validate()
    if checks['errors'] and not (a.queue_validate or a.validate):
        raise ValueError('Invalid execution queue: ' + '; '.join(checks['errors'][:8]))
    r = q.runtime(a.runtime)
    if a.job:
        out = q.capsule(a.job)
    elif a.queue_validate or a.validate:
        out = q.validate()
    elif a.dispatch or a.parallel:
        out = q.dispatch(r, a.lane)
    elif a.jobs or a.ready:
        out = {'jobs': [x for x in q.ready() if not a.lane or x['lane'] == a.lane], 'agents_launched': 0}
    else:
        out = q.health(r)
        if a.lane:
            out['lanes'] = [x for x in out['lanes'] if x['lane'] == a.lane]
            out['packages'] = [{k:v for k,v in pack.items() if k != 'jobs'} for pack in q.lanes[a.lane]['packages']]
        if a.replenish:
            out['screening'] = q.bank.get('replenishment', {})
    print(yaml.safe_dump(out, sort_keys=False, allow_unicode=True))
    return int(bool(out.get('errors')))
