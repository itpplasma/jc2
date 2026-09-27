#!/usr/bin/env python3
"""Validate this queue-only reset; no agent launch or mathematical review.

Full checkout:
  python PATH/verify.py --repo .
Packet replay:
  python PATH/verify.py --repo PACKET --baseline PACKET/original/w16-global.yaml \
    --globality-module PACKET/validation_inputs/w16_globality.py
"""
from __future__ import annotations
import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import yaml

BASE = 'b748b5ac9a1cd6c8aa0c63a83ed0c86612415792'
ORIGINAL_BLOB = 'e9aa1b240b2b3eb97e8c5cac515cf4cfb4091e11'
GLOBALITY_BLOB = '0de3d8c3cea9167946fb19701aa04502beb4e216'
QUEUE = 'docs/queue/w16-global.yaml'
PACKAGE = 'author-packet-reviews-20260927'
OWNER = 'research/jobs/W16_GLOBAL/ramified/well-founded-source-reduction/'
PINS = {
 'research/jobs/W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/ramified-pole-descent-and-terminal-bound-20260926.md': '3d6c060c155fa9f6f90076ffa306b4cb11237492',
 'research/jobs/W16_GLOBAL/ramified/mixed-residue-normal-form/result.md': 'a0200c0443ba1f245ee77206cfade2f1d8f19847',
 'research/jobs/W16_GLOBAL/ramified/mixed-residue-normal-form/source-end-pole-removal-20260926.md': '7827594d8b2f33cd4665c7126390bcf44ba278de',
 OWNER+'extremal-gcd-margin-20260927/result.md': '1e6002026951d8a324c3fbd714fee3fcaeb67fbb',
 OWNER+'ramification-gap-localization-20260927/result.md': '57df28ce7636e6e06c9561596a5760a66dd1a704',
 OWNER+'linear-jacobian-span-20260927/result.md': '401da3d409cb888ec7570d0ed4fab11258115a96',
 OWNER+'witness-space-decomposability-20260927/result.md': '4f32a4558d792cbbbadb318590f102e6e83fae5a',
}
# These IDs were read from the pinned bridge queue; the fixture is not live runtime.
EXTERNAL = {
 'W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage',
 'W16_BRIDGES/global-constant-field-adapters/q2-pure-beta-field-transfer',
 'W16_BRIDGES/global-constant-field-adapters/all-q-euler-adapter-review',
 'W16_BRIDGES/global-constant-field-adapters/mixed-beta-source-reductions-review',
}


def blob(data: bytes) -> str:
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def load(text: str) -> dict:
    class Unique(yaml.SafeLoader):
        pass
    def mapping(loader, node, deep=False):
        loader.flatten_mapping(node)
        out = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if key in out:
                raise ValueError('Duplicate YAML key: '+str(key))
            out[key] = loader.construct_object(value_node, deep=deep)
        return out
    Unique.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)
    result = yaml.load(text, Loader=Unique)
    if not isinstance(result, dict):
        raise ValueError('Queue must be a mapping')
    return result


class Fixture:
    def __init__(self, document: dict):
        self.jobs = {}
        for package in document['packages']:
            for short, raw in package['jobs'].items():
                key = f"{document['id']}/{package['id']}/{short}"
                if key in self.jobs:
                    raise ValueError('Duplicate job ID')
                self.jobs[key] = dict(raw, id=key, lane=document['id'], _package=package)
        for key in EXTERNAL:
            self.jobs[key] = dict(id=key, lane='W16_BRIDGES', state='open',
                                 _package={'consumer':'W16_SCOPE_ASSEMBLY'})
    def consumer(self, job):
        return job['_package']['consumer']


def validate(old: dict, new: dict, module) -> list[str]:
    errors = []
    if len(new.get('packages', [])) != len(old['packages'])+1:
        return ['Expected exactly one added package']
    pack = new['packages'][-1]
    if pack.get('id') != PACKAGE:
        errors.append('Wrong review package')
    if pack.get('consumer') != 'W16_INTEGRALITY' or pack.get('universal_target') != 'U1':
        errors.append('Wrong review consumer or universal target')
    restored = copy.deepcopy(new)
    restored['packages'].pop()
    job = restored['packages'][0]['jobs']['well-founded-source-reduction']
    next_test = job.pop('next_test', '')
    if not all(s in next_test for s in ['complete same P,Q', 'Do not enlarge the witness space',
                                       'One-prime regularity', 'is blocked, not an inverse criterion']):
        errors.append('Missing source-global next-test guard')
    if restored != old:
        errors.append('An existing field other than the single new next_test changed')
    jobs = pack.get('jobs', {})
    if len(jobs) != 7:
        errors.append('Expected seven frozen review requests')
    actual_pins = {}
    for short, job in jobs.items():
        if job.get('state') != 'open' or job.get('globality', {}).get('kind') != 'review':
            errors.append(short+': not an open review')
        if job.get('candidate_ref') != BASE:
            errors.append(short+': unpinned candidate revision')
        if job.get('candidate') in actual_pins:
            errors.append(short+': duplicate candidate')
        actual_pins[job.get('candidate')] = job.get('candidate_blob')
        if job.get('after'):
            errors.append(short+': review siblings must not assume each other has passed')
        if {'priority','score','rank','success_probability','weight'} & set(job):
            errors.append(short+': forbidden scheduling input')
        if len(job.get('task', '').split()) < 8:
            errors.append(short+': vague task')
    if actual_pins != PINS:
        errors.append('Candidate paths or hashes changed')
    guard = jobs.get('pole-reduction', {}).get('wait_for_runtime', [])
    expected = ['W16_BRIDGES/global-constant-field-adapters/mixed-beta-source-reductions-review']
    if guard != expected:
        errors.append('Missing pre-existing review-owner runtime guard')
    fixture = Fixture(new)
    errors += module.Globality(fixture).validate()
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--baseline', type=Path)
    parser.add_argument('--globality-module', type=Path)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    if args.baseline:
        raw = args.baseline.read_bytes()
    else:
        raw = subprocess.check_output(['git','show',BASE+':'+QUEUE], cwd=repo)
    if blob(raw) != ORIGINAL_BLOB:
        raise ValueError('Baseline bytes differ from the frozen GitHub blob')
    gp = args.globality_module or repo/'scripts/w16_globality.py'
    if blob(gp.read_bytes()) != GLOBALITY_BLOB:
        raise ValueError('Globality checker changed; review the adapter instead of assuming compatibility')
    spec = importlib.util.spec_from_file_location('pinned_globality', gp)
    if spec is None or spec.loader is None:
        raise ValueError('Could not load pinned globality checker')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    old = load(raw.decode('utf-8'))
    new_bytes = (repo/QUEUE).read_bytes()
    new = load(new_bytes.decode('utf-8'))
    errors = validate(old, new, module)
    if errors:
        raise ValueError('; '.join(errors))
    mutations = []
    for name, action in [
        ('missing-candidate', lambda p:p['jobs']['pole-reduction'].pop('candidate')),
        ('wrong-candidate-hash', lambda p:p['jobs']['pole-reduction'].update(candidate_blob='0'*40)),
        ('moving-branch-input', lambda p:p['jobs']['pole-reduction'].update(candidate_ref='main')),
        ('fake-completed-review', lambda p:p['jobs']['pole-reduction'].update(state='done')),
        ('missing-quantifier', lambda p:p['jobs']['pole-reduction']['globality'].pop('quantifiers')),
        ('extra-contract-field', lambda p:p['jobs']['pole-reduction']['globality'].update(score=99)),
        ('target-mixing', lambda p:p.update(universal_target='U2')),
        ('deleted-runtime-guard', lambda p:p['jobs']['pole-reduction'].pop('wait_for_runtime')),
    ]:
        altered = copy.deepcopy(new)
        action(altered['packages'][-1])
        if not validate(old, altered, module):
            raise ValueError('Mutation was not rejected: '+name)
        mutations.append(name)
    altered = copy.deepcopy(new)
    altered['packages'][1]['jobs']['source-degree-upper-bound']['state'] = 'done'
    if not validate(old, altered, module):
        raise ValueError('Unrelated state mutation was not rejected')
    mutations.append('unrelated-U2-promotion')
    try:
        load('a: 1\na: 2\n')
    except ValueError:
        mutations.append('duplicate-YAML-key')
    else:
        raise ValueError('Duplicate YAML keys accepted')
    fixture = Fixture(new)
    gate = module.Globality(fixture)
    key = 'W16_GLOBAL/'+PACKAGE+'/pole-reduction'
    busy = {'W16_BRIDGES/global-constant-field-adapters/mixed-beta-source-reductions-review'}
    if gate.runtime_waits(fixture.jobs[key], busy) != sorted(busy):
        raise ValueError('Runtime guard failed')
    if gate.runtime_waits(fixture.jobs[key], set()):
        raise ValueError('Spurious runtime blocker')
    # These algebra checks are weakened controls, not Keller-source constructions.
    import sympy as sp
    x,y,u,c = sp.symbols('x y u c')
    jac = lambda f,g: sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))
    if jac(x,x*y) != x:
        raise ValueError('Weakened algebra control incorrect')
    p,q = x**3*y+x, y
    if sp.expand(p.subs({x:1/u,y:-u**2+u**3*c}, simultaneous=True)) != c:
        raise ValueError('Existing R-chart membership control incorrect')
    if jac(p,q) != 1+3*x**2*y:
        raise ValueError('Existing R-chart Jacobian control incorrect')
    report = {
      'status':'PASS', 'scope':'Queue preservation and frozen review-contract validation only',
      'base':BASE, 'original_queue_blob':ORIGINAL_BLOB, 'updated_queue_blob':blob(new_bytes),
      'globality_checker_blob':GLOBALITY_BLOB,
      'existing_jobs_preserved':21, 'new_open_review_jobs':7,
      'globality_errors':[], 'hostile_mutations_rejected':mutations,
      'synthetic_runtime_guard_cases':2, 'elementary_algebra_control_identities':3,
      'candidate_blobs':'Seven paths and hashes verified through GitHub reads; mathematical proofs not reviewed by this validator',
      'ai_agents_launched':0, 'independent_mathematical_reviews':0,
      'live_runtime_observed':False, 'full_repository_scheduler_executed':False,
      'full_repository_ci':False, 'theorem_promotions':[],
    }
    text = json.dumps(report, indent=2)+'\n'
    if args.report:
        args.report.write_text(text)
    print(text, end='')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(1)
