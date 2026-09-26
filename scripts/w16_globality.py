"""Fail-closed W16 research admission, not mathematical certification."""
from __future__ import annotations
from collections import Counter

CONSUMERS = frozenset({'W16_INTEGRALITY', 'W16_SCOPE_ASSEMBLY'})
TARGETS = frozenset({'U1', 'U2', 'U3'})
KINDS = frozenset({'theorem', 'review', 'falsifier'})
FIELDS = frozenset({'kind', 'claim', 'quantifiers', 'gain', 'failure'})


class Globality:
    def __init__(self, queue):
        self.queue = queue

    def applies(self, job):
        return self.queue.consumer(job) in CONSUMERS or job['lane'].startswith('W16')

    def target(self, job):
        value = job['_package'].get('universal_target')
        return value if isinstance(value, str) else None

    def problems(self, job):
        """Check the declared proof contract. Truth/scope still require review."""
        if not self.applies(job):
            return []
        contract = job.get('globality')
        if contract is None:
            return ['globality:lemma-library']
        if not isinstance(contract, dict):
            return ['globality:invalid-contract']
        out = []
        if self.target(job) not in TARGETS:
            out.append('globality:unknown-target')
        if set(contract) != FIELDS:
            out.append('globality:contract-fields')
        if not isinstance(contract.get('kind'), str) or contract['kind'] not in KINDS:
            out.append('globality:contract-kind')
        for field in FIELDS - {'kind'}:
            value = contract.get(field)
            if not isinstance(value, str) or len(value.split()) < 4:
                out.append('globality:missing-' + field)
        kind = contract.get('kind')
        if kind == 'review' and not job.get('candidate'):
            out.append('globality:review-needs-candidate')
        if kind == 'falsifier':
            claim_id = job.get('tests_claim')
            parent = self.queue.jobs.get(claim_id) if isinstance(claim_id, str) else None
            if (parent is None or parent['id'] == job['id'] or
                    self.target(parent) != self.target(job) or
                    self.queue.consumer(parent) != self.queue.consumer(job) or
                    not isinstance(parent.get('globality'), dict) or
                    parent['globality'].get('kind') != 'theorem' or
                    self.problems(parent)):
                out.append('globality:falsifier-needs-theorem')
        return out

    def validate(self):
        errors = []
        for key, job in self.queue.jobs.items():
            if not self.applies(job):
                if 'globality' in job or self.target(job) is not None:
                    errors.append(key + ': globality is reserved for W16')
                continue
            # Old records remain resolvable for evidence and running packets.
            if 'globality' in job:
                errors += [key + ': ' + x for x in self.problems(job)]
            waits = job.get('wait_for_runtime', [])
            if not isinstance(waits, list) or any(not isinstance(x, str) for x in waits):
                errors.append(key + ': wait_for_runtime must contain job IDs')
                continue
            for other in waits:
                if other == key or other not in self.queue.jobs:
                    errors.append(key + ': invalid runtime owner ' + other)
            # A bounded test cannot become a parent of another experiment tree.
            for dep in job.get('after', []) + waits:
                parent = self.queue.jobs.get(dep)
                if parent and isinstance(parent.get('globality'), dict) and parent['globality'].get('kind') == 'falsifier':
                    errors.append(key + ': falsifiers cannot acquire descendants')
        return errors

    def runtime_waits(self, job, busy):
        return sorted(set(job.get('wait_for_runtime', [])) & busy)

    def frontier(self):
        packages = [p for lane in self.queue.lanes.values()
                    for p in lane.get('packages', [])
                    if p.get('universal_target') in TARGETS]
        targets = {}
        for target in sorted(TARGETS):
            ps = [p for p in packages if p['universal_target'] == target]
            jobs = [j for j in self.queue.jobs.values()
                    if self.applies(j) and self.target(j) == target]
            targets[target] = {
                'objectives': list(dict.fromkeys(p['target'] for p in ps)),
                'consumers': sorted({p['consumer'] for p in ps}),
                'runnable': sum(self.queue.readiness(j)['runnable'] for j in jobs),
                'job_states': dict(Counter(j['state'] for j in jobs)),
            }
        held = [j for j in self.queue.jobs.values() if self.applies(j)
                and j['state'] in {'open', 'narrowed'} and self.problems(j)]
        return {
            'relation': 'candidate OR; no new proof implication or theorem promotion',
            'targets': targets,
            'held_profile_jobs': len(held),
            'proof_status_source': 'docs/proof-graph.yaml',
            'rule': 'Quantifier reduction or a named universal-claim test; case counts are not progress.',
        }
