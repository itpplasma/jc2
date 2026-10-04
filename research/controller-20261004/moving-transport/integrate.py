#!/usr/bin/env python3
"""Integrate the height/action pivot with real ancestry and byte-preservation checks.

This script never accepts a theorem gate or writes a remote ref. It permits an
additive staging descendant of BASE, not changed authority or substituted Git.
"""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import yaml

BASE = '1aa4ef597de017ab06c362603581bb6e4cd3eca5'
PACKET = 'research/jobs/B0/structural-global-20261004/moving-cover-transport'
HEIGHT = 'research/jobs/B0/structural-global-20261004/boundary-heights-residue'
ACTION = 'research/jobs/B0/structural-global-20261004/complete-collision-action'
CONTROL = 'research/controller-20261004/moving-transport'
IDEAS = 'docs/height-action-ideas-20261004.md'
AUTHORITY = ['AGENTS.md', 'docs/proof-graph.yaml', 'docs/queue/b0.yaml',
             'docs/research-programme.md', 'docs/research-reset-20261004.md',
             'docs/agent/rules.md', 'docs/boundary-heights-residue-20261004.md',
             'docs/structural-methods-literature.md', 'docs/literature.md']
PROTECTED = ['docs/target.md', 'PLAN.md', 'docs/lane-queue.yaml',
             'docs/generic-fiber-mordell-weil.md'] + [
    directory + '/' + name for directory in [HEIGHT, ACTION]
    for name in ['result.md', 'verify.py', 'verification.json', 'freeze.json']]
ROOT = Path(__file__).resolve().parents[3]
IDS = [
    'B0_BOUNDARY_HEIGHT_MATRIX_AUTHOR_20261004',
    'B0_REVIEW_BOUNDARY_HEIGHT_MATRIX_20261004',
    'B0_COMPLETE_ACTION_FIXED_COVER_AUTHOR_20261004',
    'B0_REVIEW_COMPLETE_ACTION_FIXED_COVER_20261004',
    'B0_MOVING_HORIZONTAL_CORE_AUTHOR_20261004',
    'B0_REVIEW_MOVING_HORIZONTAL_CORE_20261004',
]
HELD = ['higher-order-degree-budget', 'marked-nonescape-criterion',
        'marked-intersection-pairing']

class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        result = {}
        for kn, vn in node.value:
            key = self.construct_object(kn, deep=deep)
            if key in result:
                raise ValueError('Duplicate YAML key: ' + str(key))
            result[key] = self.construct_object(vn, deep=deep)
        return result

def load(text):
    return yaml.load(text, Loader=UniqueLoader)

def replace_block(text, key, value):
    pattern = r'^- id: ' + re.escape(key) + r'\n.*?(?=^- id: |^[A-Za-z_][\w-]*:|\Z)'
    matches = list(re.finditer(pattern, text, re.M | re.S))
    if len(matches) != 1:
        raise ValueError('Expected exactly one block: ' + key)
    hit = matches[0]
    return text[:hit.start()] + yaml.safe_dump([value], sort_keys=False, width=106) + text[hit.end():]

def append_section(text, heading, body):
    if heading in text:
        raise ValueError('Already integrated: ' + heading)
    return text.rstrip() + '\n\n' + heading + '\n\n' + body.strip() + '\n'

def after_title(text, insertion):
    if not text.startswith('# ') or '\n' not in text:
        raise ValueError('Expected Markdown title')
    first, rest = text.split('\n', 1)
    return first + '\n\n' + insertion.strip() + '\n' + rest

IDEA_TEXT = '''# Height/action ideas after executing the moving-cover transport test

2026-10-04. This is a design and stopping-condition note, not an acceptance
registry. Read the canonical graph and B0 queue for author/review state.

## What the favorite actually produced

The complete boundary-height construction already on main uses integral
classes b*Z_a-d_a*Z_0, without inventing a degree-one point. Every vertical
correction, including infinity and repeated fibre multiplicities, is retained.
The correction has a plus sign multiplying a negative-definite inverse matrix.
The resulting rank is N+n_inf-nu_P-1. Positivity is genuine but does not supply
an independent upper budget. Even an N-free upper bound would need enough
numerical strength to exclude the actual N>0 range.

The residue fallback already computed a full adjunction/involution condition
and a control with retained ramification. The complete-action continuation
proved rigidity for P=f(t)+p(s), while exposing the moving-P operator failure.
These prior results are preserved, registered for separate independent review,
and not counted as new discoveries in the transport packet.

## The executed new discriminator

For P monic of s-degree m>=2, permit ANY polynomial target drift a(t,z):

    partial_t + a(t,z) partial_z
              |
              | z=P(t,s)
              v
    partial_t + (a(t,P)-P_t)/P_s partial_s.

An everywhere-polynomial lift exists precisely for
P=p(s-u(t))+v(t). All drifts in that class are parametrized by the critical-value
polynomial in the new proof. With an actual Keller mate, v is affine linear
with nonzero slope and the proof writes both polynomial inverse compositions.

This is a complete classification of that repair, not a new universal source
reduction. In the fixed monic frame P=s+(t+s^2)^2, Q=t+s^2, an actual polynomial
automorphism has no such drift in any polynomial degree. Changing the frame
may change this property; a universal frame-selection theorem is not supplied.

For zero drift, the largest polynomial subalgebra regular under every iterate
is exactly C[t,P], not all of C[t,s]. The original source coordinate acquires
pole orders 1-n(r+1) along a polar factor of multiplicity r. The actual action
primitive survives the first derivative but the second has every forced polar
pole. Endpoint differences can cancel poles; one-point estimates are not a
pairwise conductor-exclusion theorem.

## Ideas retained, with a precise admission test

**Q-coupled height budget.** Work with the existing height matrix, not another
construction of it. The complete Q-ramification divisor gives the canonical
class relation K_C=R_Q-2 Q^*(infinity). Form its integral degree-zero class
mu*K_C-(2g-2)*Q^*(infinity) in the existing boundary lattice. A candidate must
compare its corrected height or an explicitly named mixed height with a bound
from the SAME finite map, including all Q-poles, critical multiplicities and
fibre corrections. Merely inserting that relation into the known matrix is
bookkeeping; identify a genuinely independent inequality and show algebraically
that its strength would rule out the relevant N>0 range. This design remains
held until such an inequality is specified. No rank, positivity, or slope
identity is relabelled a new bound.

**Moving-pair action comparison.** Keep the actual first-output pair field,
the complete Q-collision divisor, the function L with L_s=P_s Q, and the
horizontal operator on both endpoints. The exact starting law is
nabla_pair(Delta L)=-kappa*(v-u). The prospective discriminator is a comparison
of complete divisors of this equality on a compactified pair curve: each
finite polar term and every infinity term must be computed, including endpoint
cancellation. Do not declare the one-point orders to be pairwise orders, demand
an everywhere-regular polynomial drift already classified above, or use the
fixed-cover t-degree argument on a moving field. A new inequality or a proved
lawful filtration is required before a sign/exclusion consumer can run.

Both designs must separate original Keller ramification from ramification of
(t,P). Neither is an established terminal route or an authorization for remote
workers. A failed design returns its exact missing comparison; no degree census,
component-only repair or new undefined finite-module construction follows it.

## Globality and review discipline

Do not stop at a renamed equivalent condition. A universal existence claim for
the regularizing drift or for a degree-one boundary class would be an unproved
inverse-strength premise. A positive theorem here is the written classification
and its explicit conditional inverse, not unrestricted JC2.

The source map must stay visible:

    original Keller F=(P,Q)        finite auxiliary projection (t,P)
          degree mu                          degree m
          unramified on S                    ramified at P_s=0

These maps have different targets, degrees and boundary meanings. The forced
poles occur on retained source curves of the auxiliary projection. They are not
new missing divisors of the original finite normalization.

No new theory is prohibited permanently. Reopen an old approach with a verified
new premise and an explicit original-source adapter, not by increasing its drift,
jet, layer or sample bound. Independent reconstruction precedes any promotion.
'''

PROGRAMME_TEXT = '''The requested generic-fibre Jacobian/height pivot has already been executed at
`research/jobs/B0/structural-global-20261004/boundary-heights-residue/`. Its
corrected height rank equals the existing Picard rank, with no new upper budget.
The complete-action fallback is in the adjacent `complete-collision-action/`
packet. Its fixed-pair theorem does not freeze a general first-output cover.

The new `moving-cover-transport/` packet finishes the polynomial-transport repair
in every drift degree: P_t+b P_s=a(t,P) with polynomial a,b holds exactly for
P=p(s-u(t))+v(t), and parametrizes all a,b. In the Keller case it constructs the
polynomial inverse. The given-frame existence premise fails even on an explicit
automorphism. The zero-drift all-iterate polynomial core is C[t,P]; source and
actual-action primitive pole growth are computed exactly. These are author
results, not a universal source exclusion or accepted mathematical gates.

Use `docs/height-action-ideas-20261004.md` for the remaining design questions:
a quantitatively sufficient Q-coupled height inequality, or a complete
moving-pair action/pole comparison with a new filtration or inequality. Both
are held until concrete new information is supplied. Do not run another drift
or jet degree census. Three older open discovery capsules are held prospectively;
their evidence and prerequisites remain, and no running process is stopped.
The unrestricted target, current OR routes and all old acceptances are unchanged.'''

RULE_TEXT = '''Keep the auxiliary finite projection (t,P) distinct from the original Keller
map (P,Q). Its source polar curve P_s=0 consists of retained points; its degree
m is not the generic Keller degree mu. Polynomial transport with t-speed one
and arbitrary polynomial target drift is completely classified by the current
moving-cover-transport author packet. Do not launch larger drift-degree searches
or assume that a lawful monic frame admits such a lift.

The exact action primitive has a polynomial first horizontal derivative and a
forced polar second derivative. All-iterate regularity has core C[t,P]. A new
pairwise argument must track possible endpoint cancellations and every finite
and infinite place; individual pole orders do not settle their difference.

Height positivity is not an independent upper height budget. Keep integral
degree normalization, the constant-trace hypothesis, vertical corrections and
all markings. An N-free estimate must be quantitatively incompatible with N>0
before it is called a terminal comparison. Preserve prior author packets and
require fresh scoped reviews; tests and citations never accept theorem gates.'''

PIVOT_TEXT = '''The requested height and residue work is not pending construction: its full
matrix and fixed-cover action proof are in the preceding sections. The new
moving-cover-transport packet finishes the next polynomial-lift test, with
arbitrary drift degrees. The lift equation P_t+b P_s=a(t,P) is equivalent to
P=p(s-u(t))+v(t). Its Keller specialization has the explicit polynomial inverse
written in the proof. This does not produce the premise for every Keller pair;
an actual automorphism forbids every such drift in its displayed monic frame.

The zero-drift stable polynomial core and exact poles are also computed. A
finite derivative prefix, a finite rational lattice, or naive repeated moment
differentiation cannot replace the missing moving-pair comparison. The actual
primitive survives once, not twice; endpoint cancellations remain separate.

Canonical author and independent-review nodes now register all three packets.
The strategy and idea documents distinguish completed constructions from the
two still-unsupplied quantitative comparisons. No N=0, R_fin<=0, I*T=0 or
unrestricted inverse is claimed. See `docs/height-action-ideas-20261004.md`.'''

def contract(kind, claim, scope, gain, failure):
    return dict(kind=kind, claim=claim, quantifiers=scope, gain=gain, failure=failure)

def new_nodes():
    specifications = [
        (IDS[0], IDS[1], HEIGHT,
         'Construct the integral boundary height matrix with every vertical correction; its rational kernel is torsion and its rank is N+n_inf-nu_P-1.',
         'No independent height upper budget, N=0 or terminal inequality is supplied. The existing residue control is non-Keller; preserve its full hypotheses.'),
        (IDS[2], IDS[3], ACTION,
         'For P=f(t)+p(s), a finite birational everywhere-unramified nodal primitive projection satisfying the complete nonzero actual action law is normal.',
         'The separated-P source condition is substantive. All added conductor components remain; the moving-cover derivative is not the frozen partial_t.'),
        (IDS[4], IDS[5], PACKET,
         'Classify every polynomial drift with a regular lift through a monic P: P_t+b P_s=a(t,P) holds exactly for P=p(s-u(t))+v(t). Give its explicit Keller inverse, the core S_infty=C[t,P], and exact iterated polar orders.',
         'No arbitrary-source regularizing drift exists in every frame, as an actual automorphism shows. No global height bound, complete gluing exclusion or unrestricted JC2 consequence is obtained.')]
    result = []
    for author, reviewer, directory, statement, boundary in specifications:
        result.append(dict(id=author, status='OPEN', kind='author-result', source_ref=BASE,
                           gate_accepted=False, review='pending', statement=statement,
                           boundary=boundary, files=[directory+'/result.md', directory+'/verify.py', directory+'/freeze.json']))
        result.append(dict(id=reviewer, status='OPEN', kind='review-gate', source_ref=BASE,
                           gate_accepted=False, review='pending',
                           statement='Independently reconstruct the complete scope and proof of '+author+'.',
                           boundary='Accept only the stated scoped result after fresh reconstruction. No automatic global gate, existence premise or independent numerical budget is supplied.',
                           files=[directory+'/result.md', directory+'/freeze.json']))
    return result

def new_package():
    jobs = {}
    definitions = [
        ('boundary-height-matrix', HEIGHT, IDS[1],
         'The degree-normalized corrected height matrix is defined without a degree-one point and has the exact recorded kernel and rank.',
         'All actual boundary multisections and vertical corrections, including infinity and nontrivial residue degrees.',
         'The completed matrix is available for review; no independent upper bound was obtained.',
         'A degree-one point or wrong correction sign is assumed, a fibre is omitted, or rank equality is treated as an upper budget.'),
        ('complete-fixed-pair-action', ACTION, IDS[3],
         'The full actual action law excludes nontrivial nodal gluing for the separated first-output pair cover.',
         'All polynomial degrees and every collision component at the stated fixed-cover, finite, unramified nodal scope.',
         'Review the complete fixed-cover argument, not an unproved source transformation.',
         'A selected component substitutes for the full conductor or frozen differentiation is used on a moving relation.'),
        ('moving-polynomial-transport', PACKET, IDS[5],
         'All polynomial regularizing drifts exist precisely for a translated fixed monic polynomial plus a base polynomial; the Keller inverse and zero-drift polynomial core are explicit.',
         'Every monic P in C[t,s] of s-degree at least two and every polynomial drift degree; the core additionally uses the proved generic-fibre constant-field hypothesis.',
         'Finish the entire regular-polynomial transport repair, including a genuine no-drift automorphism control and exact moment poles.',
         'Monicity, critical multiplicities, finite ramification, descent or endpoint cancellation is omitted, or a given-frame obstruction is called noninvertibility.')]
    for name, directory, gate, claim, scope, gain, failure in definitions:
        jobs[name] = dict(state='done', task=claim,
                          structural_contract=contract('theorem', claim, scope, gain, failure),
                          candidate=directory+'/result.md', result=directory+'/result.md', review='pending',
                          outcome='Author execution recorded; independent mathematical reconstruction NOT RUN. No theorem gate accepted or worker launched.')
        jobs['review-'+name] = dict(state='open', task='Fresh independent reconstruction of '+name+' with its exact original-source and control hypotheses.',
                          structural_contract=contract('review', claim, scope, 'Certify only this scoped author argument.', failure),
                          candidate=directory+'/result.md', review_policy='fresh-independent-Sol', review_gate=gate)
    jobs['q-coupled-height-budget'] = dict(state='blocked',
        task='Supply an independent inequality for the corrected height of the explicit degree-zero Q-canonical boundary class mu*K_C-(2g-2)*Q^*(infinity), or a named mixed pairing, and test whether its actual numerical strength excludes N>0.',
        structural_contract=contract('theorem',
            'A new same-map inequality strictly improves on the existing boundary-height rank, slope and Riemann-Hurwitz identities.',
            'Every actual Keller source within its expressly declared generic-fibre scope; all multisections, residue degrees, polar indices and fibre corrections retained.',
            'A quantitatively sufficient bound, not positivity or an N-free expression alone.',
            'The proposed bound is the same corrected intersection identity, omits a constant trace or vertical correction, or still allows the entire N>0 range.'),
        requires=[IDS[1]], note='A concrete new inequality and its source adapter must be supplied before admission. No bound is claimed by this queue title.')
    jobs['moving-pair-action-comparison'] = dict(state='blocked',
        task='On the complete moving P-pair field, compare divisors of nabla_pair(Delta L)=-kappa*(v-u), retaining every finite polar and infinity contribution and all endpoint cancellations; supply a lawful filtration or independent inequality.',
        structural_contract=contract('theorem',
            'A new moving-cover comparison constrains the complete Q-collision divisor beyond the already known exact action identity.',
            'Actual monic polynomial Keller first components and their full pair covers; no fixed-cover or regular polynomial-lift assumption.',
            'A source-derived exclusion or numerical restriction not supplied by one-point pole growth.',
            'Endpoint poles are declared noncancelling without proof, source polar degree is confused with Keller degree, or the classified regularizing drift is assumed to exist.'),
        requires=[IDS[3], IDS[5]], note='Held until an explicit comparison is frozen; existing action identities and generic flatness do not unblock it.')
    return dict(id='height-action-transport-20261004',
                target='Integrate the executed height/action pivot and complete the polynomial-transport classification; retain only explicit quantitative or moving-pair reopening tests.',
                consumer='B0_NEW_GLOBAL_INPUT',
                falsifier='A new carrier, unproved existence assumption or restricted inverse is passed off as an unrestricted source exclusion.',
                inputs=['B0_NEW_GLOBAL_INPUT'], jobs=jobs)

def transform(inputs):
    outputs = dict(inputs)
    graph = load(inputs['docs/proof-graph.yaml'])
    old = {n['id']: n for n in graph['nodes']}
    if len(old) != len(graph['nodes']) or any(i in old for i in IDS):
        raise ValueError('Duplicate IDs or already integrated')
    text = inputs['docs/proof-graph.yaml']
    if text.count('\nresearch_links:') != 1:
        raise ValueError('Ambiguous graph insertion')
    text = text.replace('\nresearch_links:', '\n'+yaml.safe_dump(new_nodes(), sort_keys=False, width=106)+'research_links:', 1)
    root = copy.deepcopy(old['B0_NEW_GLOBAL_INPUT'])
    root['next_test'] = ('Read the executed boundary-height, complete-action and moving-cover-transport packets and docs/height-action-ideas-20261004.md. The height rank is not an independent upper budget. Every polynomial drift repair is now classified and fails automatically in some actual automorphism frames; the zero-drift core is C[t,P] with forced source-polar poles. Obtain a genuinely Q-coupled quantitative inequality or a complete moving-pair comparison with every polar/infinity correction. Do not reopen derivative, drift-degree, jet, or fixed-cover censuses. Independent review is required; unrestricted JC2 remains open.')
    root['evidence_refs'] = list(dict.fromkeys(root.get('evidence_refs', []) + IDS[::2]))
    outputs['docs/proof-graph.yaml'] = replace_block(text, root['id'], root)
    after = load(outputs['docs/proof-graph.yaml'])
    now = {n['id']: n for n in after['nodes']}
    if len(now) != len(after['nodes']) or len(now) != len(old)+6:
        raise ValueError('Unexpected node count')
    for key, prior in old.items():
        expected = root if key == root['id'] else prior
        if now[key] != expected:
            raise ValueError('Unrelated mathematical node changed: '+key)
    for key in graph:
        if key != 'nodes' and graph[key] != after.get(key):
            raise ValueError('Graph routes or metadata changed: '+key)

    queue = load(inputs['docs/queue/b0.yaml'])
    previous = copy.deepcopy(queue)
    matches = [p for p in queue['packages'] if p['id']=='architecture-restart-20261004']
    if len(matches)!=1:
        raise ValueError('Expected existing restart package')
    package = matches[0]
    held = []
    for name in HELD:
        job = package['jobs'][name]
        if job['state']=='open':
            job['state']='blocked'
            job['pivot_hold']='Prospective discovery hold after the executed height/action/transport tests. Preserve all evidence and prerequisites; runtime ownership is unobserved and no process is stopped. Reopen with a concrete new source-dependent comparison, not more parameter orders or unmarked identities.'
            held.append(name)
    fresh = new_package()
    if any(p['id']==fresh['id'] for p in queue['packages']):
        raise ValueError('Duplicate new package')
    queue['packages'].append(fresh)
    qt = replace_block(inputs['docs/queue/b0.yaml'], package['id'], package)
    qt = qt.rstrip()+'\n'+yaml.safe_dump([fresh],sort_keys=False,width=106)
    if load(qt) != queue:
        raise ValueError('Queue serialization changed its structure')
    for p0,p1 in zip(previous['packages'], queue['packages']):
        if p0['id']!=package['id'] and p0!=p1:
            raise ValueError('Unrelated package changed')
        if p0['id']==package['id']:
            for key,value in p0.items():
                if key!='jobs' and value!=p1.get(key):
                    raise ValueError('Old package contract changed')
            for name,job0 in p0['jobs'].items():
                expected=copy.deepcopy(job0)
                if name in held:
                    expected['state']='blocked'
                    expected['pivot_hold']=p1['jobs'][name]['pivot_hold']
                if p1['jobs'][name]!=expected:
                    raise ValueError('Old job evidence or prerequisites changed: '+name)
    outputs['docs/queue/b0.yaml']=qt

    outputs[IDEAS]=IDEA_TEXT
    outputs['AGENTS.md']=after_title(inputs['AGENTS.md'], '> **MOVING-COVER TRANSPORT 2026-10-04.** The height/action pivot has been executed; read `docs/height-action-ideas-20261004.md` and the `moving-cover-transport/` packet. All polynomial drift repairs in a specified monic frame are classified, not assumed to exist. The auxiliary polar curve is not the original Keller boundary. Preserve prior results and pending reviews; no new degree census or undefined sign job.')
    outputs['docs/research-programme.md']=append_section(inputs['docs/research-programme.md'], '## Height/action pivot and complete transport test (2026-10-04; author-only)', PROGRAMME_TEXT)
    outputs['docs/agent/rules.md']=append_section(inputs['docs/agent/rules.md'], '## Height/action and moving-transport discipline', RULE_TEXT)
    outputs['docs/research-reset-20261004.md']=after_title(inputs['docs/research-reset-20261004.md'], '> **EXECUTED FOLLOW-THROUGH.** Read `docs/height-action-ideas-20261004.md`. The height matrix does not supply a new upper budget; all polynomial drift repairs of the moving source cover are now classified. Do not identify ramification of (t,P) with missing boundary ramification of (P,Q), or a one-point pole with a noncancelling endpoint difference.')
    outputs['docs/boundary-heights-residue-20261004.md']=append_section(inputs['docs/boundary-heights-residue-20261004.md'], '## Complete polynomial-transport classification — 2026-10-04', PIVOT_TEXT)
    outputs['docs/structural-methods-literature.md']=after_title(inputs['docs/structural-methods-literature.md'], '> **Current quantitative boundary:** `docs/height-action-ideas-20261004.md` separates the completed height/action/transport calculations from the still-unproved global comparison. A named positivity theorem or analogy does not supply that comparison.')
    literature='''Primary Stacks HTML for Section 53.12 (tag 0C1B) and Lemma 53.12.4 (tag 0C1F) was read for the tame differential/Riemann-Hurwitz calculation used in the moving-cover-transport proof. The finite-etale affine-line consequence is reconstructed there; no new Keller theorem is imported from it.

T. Shioda, *Mordell-Weil lattices for higher genus fibration*, Proc. Japan Acad. Ser. A 68 (1992), 247-250, [DOI](https://doi.org/10.3792/pjaa.68.247). Author-uploaded primary text: introduction (rational-point and trivial-trace hypotheses), height construction and Theorem 2.4 read selectively; not a full reconstruction of every statement. The attempted direct PDF fetch did not succeed in this pass. The existing integral multisection normalization is retained, not replaced by an assumed rational point. No independent upper budget follows merely by citing the pairing.'''
    outputs['docs/literature.md']=append_section(inputs['docs/literature.md'], '### Moving-cover transport and height-scope check (4 October 2026)', literature)
    receipt=dict(base=BASE, old_statuses_preserved=len(old), new_author_nodes=3,
                 new_review_gates=3, mathematical_gates_accepted=0,
                 old_routes_and_metadata_preserved=True, new_queue_jobs=len(fresh['jobs']),
                 discovery_jobs_held=held, old_job_evidence_and_prerequisites_preserved=True,
                 runtime_ownership='UNOBSERVED', mathematical_workers_launched=0,
                 jc2_completed=False)
    return outputs,receipt

def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT),*args],stderr=subprocess.STDOUT,timeout=60)

def main():
    git('merge-base','--is-ancestor',BASE,'HEAD')
    for path in AUTHORITY+PROTECTED:
        if (ROOT/path).read_bytes()!=git('show',BASE+':'+path):
            raise ValueError('Reconcile changed input before integration: '+path)
    if (ROOT/IDEAS).exists():
        raise ValueError('New idea file already exists')
    inputs={path:(ROOT/path).read_text() for path in AUTHORITY}
    outputs,receipt=transform(inputs)
    for path in AUTHORITY:
        if (ROOT/path).read_text()!=inputs[path]:
            raise ValueError('Concurrent edit: '+path)
    manifest=dict(read_base=BASE,staged_input_commit=git('rev-parse','HEAD').decode().strip(),
                  independent_mathematical_review='NOT RUN',jc2_completed=False,
                  sources={},files={})
    for path in AUTHORITY+PROTECTED:
        data=git('show',BASE+':'+path)
        manifest['sources'][path]=dict(blob=git('rev-parse',BASE+':'+path).decode().strip(),sha256=hashlib.sha256(data).hexdigest())
    for name in ['result.md','verify.py','checks.json']:
        data=(ROOT/PACKET/name).read_bytes()
        manifest['files'][name]=dict(sha256=hashlib.sha256(data).hexdigest(),bytes=len(data))
    for path,text in outputs.items():
        (ROOT/path).write_text(text)
    for path in PROTECTED:
        if (ROOT/path).read_bytes()!=git('show',BASE+':'+path):
            raise ValueError('Protected bytes changed: '+path)
    (ROOT/PACKET/'freeze.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    (ROOT/CONTROL/'integration.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps(receipt,sort_keys=True))

if __name__=='__main__':
    main()
