#!/usr/bin/env python3
"""Temporary, branch-guarded integration of the scoped G1 author proof.

No network calls, ref changes or pushes. The isolated verification caller
replays all checks before committing the integration, then deletes this file.
"""
from __future__ import annotations
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
import yaml

ROOT=Path(__file__).resolve().parents[1]
BASE='932a9966b7e24069d5d1af7e4ead6834464b87af'
BRANCH='backup/g1-character-derham-20260914'
D='research/general-pq-carry-20260911/'
NODE='direct-g1-character-derham-global-obstruction'
NOTE='g1-character-derham-global-obstruction.md'
MARK='G1 character-localization backup, 14 September 2026'
EXPECTED={
 'AGENTS.md':'f731b9accf5a944c5be78d11e3d4454dc936d788',
 D+'escaping-divisor-kummer-specialization-obstruction.md':'796fdae0e22f00b1818dfea720746462d83d327d',
 D+'g1-global-comparisons-tested.md':'5e9fd0c2a199edd626b8e7a23cc56ceff385e7f5',
 D+'effective-root-characters-and-forcing-multiplier.md':'958d6cf0077cbad4efce8d48b6110154d3f65f45',
 D+'two-ended-dictionary-and-global-budget.md':'ac8a342fed7fe698c4f472ec195383d938a09e4f',
 D+'finite-magnus-transverse-packet.md':'23eb07ef7eb6ceb6346b1389b858b1bb5d261663',
 D+'dc2-full-moment-boundary-transfer.md':'17180e98dbfd05588cac5fc53181c9c75279259e',
}

def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()

def guard():
    if git('branch','--show-current')!=BRANCH:
        raise SystemExit('Refusing integration outside the isolated backup branch')
    subprocess.run(['git','merge-base','--is-ancestor',BASE,'HEAD'],cwd=ROOT,check=True)
    for path,sha in EXPECTED.items():
        if git('rev-parse',f'{BASE}:{path}')!=sha:
            raise SystemExit(f'Frozen mathematical input mismatch: {path}')

def append_once(path,text):
    p=ROOT/path
    if MARK not in p.read_text():
        p.write_text(p.read_text().rstrip()+'\n\n'+text.strip()+'\n')

NODE_YAML=f'''  - id: {NODE}
    status: AUTHOR-PROOF-scoped
    execution: BACKUP-CONTROL-AUTHOR-REVIEW-PENDING
    files:
      - {D}{NOTE}
      - {D}g1-character-derham-predictions.md
      - {D}g1-character-derham-self-review.md
      - {D}check_g1_character_derham.py
      - {D}oracle_g1_character_derham.py
    depends_on:
      - direct-finite-magnus-integral-source-cover
      - direct-finite-transverse-pole-detector
    result: >-
      For every complete polynomial Keller pair, affine Kummer de Rham
      localization is a quasi-isomorphism in every nontrivial character.
      A finite C[Q]-linear operator regularizes arbitrary polynomial-source
      top forms modulo an exact form. Its canonical regular representative
      gains exactly N*rho pole order at a horizontal escaping coefficient
      pole. Outcome C for ordinary character extension-obstruction tests;
      not a G1 producer and not vanishing of all cover cohomology.
    boundary: >-
      E and F remain distinct. No ordinary local specialization is constructed.
      The boundary cost is for this operator, not optimality over all choices.
      Full weighted moments, invariant dual weights and bounded-pole lattices
      are outside the no-go scope. Abstract cyclic nonresonance is standard;
      the complete Keller pair supplies the polynomial-source operator.
    missing: >-
      An original-polynomial-derived representative-sensitive admissible
      boundary lattice or weighted residue bound detecting the prescribed
      function principal part, with every other pole retained. G1 OPEN.
    review: >-
      AUTHOR PROOF and self-audit; exact SymPy checker and independently
      implemented stdlib Fraction/matrix oracle PASS locally. No independent
      mathematical reviewer or formal certification; no terminal promotion.
'''

def integrate():
    guard()
    gp=ROOT/'docs/proof-graph.yaml'
    old=gp.read_text(); data=yaml.safe_load(old)
    ids={n['id'] for n in data['nodes']}
    for dep in ('direct-finite-magnus-integral-source-cover','direct-finite-transverse-pole-detector'):
        if dep not in ids: raise SystemExit(f'Missing dependency: {dep}')
    if NODE not in ids:
        start=re.search(r'^nodes:\s*$',old,re.M)
        if not start: raise SystemExit('Missing nodes list')
        end=re.search(r'^[A-Za-z_][A-Za-z_0-9-]*:',old[start.end():],re.M)
        at=start.end()+end.start() if end else len(old)
        old=old[:at].rstrip()+'\n\n'+NODE_YAML+'\n'+old[at:]
    producer='direct-residual-transverse-regularity-producer'
    m=re.search(r'^  - id: '+producer+r'\s*$',old,re.M)
    if not m: raise SystemExit('Missing G1 producer')
    nxt=re.search(r'^  - id:',old[m.end():],re.M)
    at=m.end()+nxt.start() if nxt else len(old)
    if '    character_localization_addendum:' not in old[m.start():at]:
        addition=f'''    character_localization_addendum: >-
      {NOTE} constructs the complete-polynomial global character comparison
      and proves its ordinary extension obstruction identically zero.
      Canonical pole removal costs N*rho at an escaping coefficient pole.
      Function regularity, weighted moments and admissible boundary lattices
      remain separate; the actual G1 bridge stays OPEN. Outcome C only.
'''
        old=old[:at].rstrip()+'\n'+addition+'\n'+old[at:]
    before={n['id']:n.get('status') for n in data['nodes']}
    after={n['id']:n.get('status') for n in yaml.safe_load(old)['nodes']}
    if any(after.get(k)!=v for k,v in before.items()):
        raise SystemExit('Existing proof status would change')
    gp.write_text(old)
    pp=ROOT/'PLAN.md'; plan=pp.read_text()
    if MARK not in plan:
        anchor=re.search(r'^## 8\.',plan,re.M)
        if not anchor: raise SystemExit('Missing PLAN section-8 anchor')
        addition=f'''### {MARK}

Explicitly user-requested independent backup, without a corner-machine premise.
`{NOTE}` is an AUTHOR PROOF outcome C: every nontrivial-character affine Kummer
class extends, including arbitrary original-source polynomial observables.
The canonical operator gains N*rho boundary pole order. Ordinary class extension
cannot imply function regularity. Both exact implementations and their hostile
tests pass locally; independent mathematical review is pending. The first G1
gap is still a representative-sensitive global boundary lattice or weighted
residue bound retaining every other pole. This records a scoped backup control,
not reactivation or promotion of the parked producer. Main/max statuses stay.

'''
        pp.write_text(plan[:anchor.start()].rstrip()+'\n\n'+addition+plan[anchor.start():])
    common=f'''## {MARK}

See `{NOTE}` for the user-requested independent AUTHOR PROOF outcome C.
Nontrivial-character de Rham localization of the actual affine Kummer cover is
a quasi-isomorphism. An explicit finite global polynomial-source operator
regularizes top forms modulo exact forms; its canonical output gains N*rho
boundary pole order at a genuine horizontal coefficient pole. Class extension
is not function regularity. E and F are not identified, no ordinary local
specialization is revived, and all existing G1 OPEN labels remain intact.
Independent identity implementations pass locally; mathematical review pending.
'''
    append_once(D+'escaping-divisor-kummer-specialization-obstruction.md',common+'''
The new comparison is a global differential-complex inclusion and C[Q]-linear
operator, not a local O-linear principal-parts map. No function principal part
at F is declared zero.
''')
    append_once(D+'g1-global-comparisons-tested.md',common+'''
The extension obstruction vanishes with arbitrary polynomial source weights,
not only the old top-block trace weights. This does not make H_dR of the cover
zero. Invariant dual weights, full weighted moments and prescribed boundary
pole lattices are outside this scope; all other contributions remain.
''')
    append_once(D+'dc2-full-moment-boundary-transfer.md',common+'''
This does NOT kill Theta or any full weighted moment. Multiplication by
1/(z-Q) does not factor through the ordinary class of an exact differential.
The covariance G_(D_Q b)=partial_z G_b and every other boundary term remain.
''')
    append_once(D+'two-ended-dictionary-and-global-budget.md',common+'''
The new rho is actual target ramification, not source-chart or residue-cover
index. No opposite, exceptional, Q-polar or special-fibre contribution is
deleted; no budget identity or existing evidence class changes.
''')
    review=ROOT/(D+'g1-character-derham-self-review.md')
    if '## Repository candidate freeze before replay' not in review.read_text():
        names=(NOTE,'g1-character-derham-predictions.md','check_g1_character_derham.py','oracle_g1_character_derham.py')
        rows=['\n## Repository candidate freeze before replay\n']
        for name in names:
            digest=hashlib.sha256((ROOT/D/name).read_bytes()).hexdigest()
            rows.append(f'- `{name}`: `{digest}`')
        review.write_text(review.read_text().rstrip()+'\n'+'\n'.join(rows)+'\n')
    fp=ROOT/'scripts/frozen-checks.yaml'; frozen=yaml.safe_load(fp.read_text()) or {}
    if NODE not in frozen:
        entry={NODE:{'command':['python3 check_g1_character_derham.py','python3 oracle_g1_character_derham.py'],
            'cwd':D.rstrip('/'),'cap_seconds':300,'expect':'"status": "PASS"','result':'PENDING','files':{}}}
        fp.write_text(fp.read_text().rstrip()+'\n'+yaml.safe_dump(entry,sort_keys=False,width=100))
    print(json.dumps({'status':'INTEGRATED','node':NODE,'base':BASE,'branch':BRANCH}))

def hostiles():
    guard()
    patterns=('check_*escaping*divisor*kummer*.py','check_*g1*global*comparison*.py',
        'check_*finite*magnus*transverse*.py','check_*two*ended*dictionary*.py',
        'check_descent_versus_boundary_cusp.py','check_local_boundary_cusp_lemma.py')
    found=set()
    for pattern in patterns: found.update((ROOT/D).rglob(pattern))
    if len(found)<2: raise SystemExit('Expected older hostile checkers were not found')
    print('Older G1 checker paths:',*[str(p.relative_to(ROOT)) for p in sorted(found)],sep='\n',flush=True)
    for p in sorted(found):
        print(f'REPLAY {p.relative_to(ROOT)}',flush=True)
        subprocess.run([sys.executable,p.name],cwd=p.parent,check=True,timeout=300)
    print(json.dumps({'status':'PASS','older_checker_count':len(found)}),flush=True)

if __name__=='__main__':
    if sys.argv[1:]==['--hostiles']: hostiles()
    elif not sys.argv[1:]: integrate()
    else: raise SystemExit('Usage: integrate_g1_character_derham.py [--hostiles]')
