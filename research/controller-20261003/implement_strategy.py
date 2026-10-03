#!/usr/bin/env python3
"""Surgical controller migration; preserve all mathematical statuses and old job IDs.

Run from a checkout based on BASE. This writes the declared authority files but
never commits, pushes, launches agents, or runs a solver. Readable provenance.
"""
from __future__ import annotations
import copy, json, re, subprocess, sys
from pathlib import Path
import yaml
BASE='7dcd70f46911753896720f2d26113434ca90ac86'
ROOT=Path(__file__).resolve().parents[2]
PREFIX='B0/structural-global-20261003'
PROOF='research/jobs/'+PREFIX+'/ramification-dictionary/result.md'
CAND='research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/'
EULER='research/jobs/B0/source-global-sol-20261002/euler-family/'
TAG='structural-extraction-20261003'

class Unique(yaml.SafeLoader):
    def construct_mapping(self,node,deep=False):
        self.flatten_mapping(node); out={}
        for k,v in node.value:
            key=self.construct_object(k,deep=deep)
            if key in out: raise ValueError('Duplicate YAML key '+str(key))
            out[key]=self.construct_object(v,deep=deep)
        return out

def load(text): return yaml.load(text,Loader=Unique)
def dump(data): return yaml.safe_dump(data,sort_keys=False,allow_unicode=True,width=105)
def read(path): return (ROOT/path).read_text()
def write(path,text): (ROOT/path).write_text(text)
def base_read(path):
    return subprocess.check_output(['git','show',BASE+':'+path],cwd=ROOT,text=True)
def exactly_once(text,old,new):
    if text.count(old)!=1: raise ValueError('Nonunique migration anchor: '+old[:100])
    return text.replace(old,new,1)
def node_replace(text,node):
    pat=r'^- id: '+re.escape(node['id'])+r'\s*\n.*?(?=^- id: |^[A-Za-z_][A-Za-z0-9_-]*:|\Z)'
    out,n=re.subn(pat,lambda _:dump([node]),text,count=0,flags=re.M|re.S)
    if n!=1: raise ValueError('Nonunique node '+node['id'])
    return out

def node(id,statement,**kw):
    return dict(id=id,status='OPEN',statement=statement,source_ref=BASE,**kw)
def contract(kind,claim,gain,failure,domain='Every actual characteristic-zero polynomial plane Keller source in the declared complete source scope; no degree cutoff.'):
    return dict(kind=kind,claim=claim,quantifiers=domain,gain=gain,failure=failure)
def job(task,claim,gain,failure,kind='theorem',**kw):
    return dict(state='open',task=task,structural_contract=contract(kind,claim,gain,failure),**kw)

def main():
    graph_path='docs/proof-graph.yaml'; queue_path='docs/queue/b0.yaml'
    graph_text=read(graph_path); graph=load(graph_text)
    if TAG in graph_text: raise ValueError('Migration already applied; do not repeat')
    for p in [graph_path,queue_path,'docs/lane-queue.yaml','PLAN.md','scripts/lane_queue.py','docs/agent/rules.md','AGENTS.md']:
        if read(p)!=base_read(p): raise ValueError('Authority file differs from pinned base: '+p)
    immutable=read('docs/target.md')
    oldnodes={n['id']:copy.deepcopy(n) for n in graph['nodes']}
    queue=load(read(queue_path)); oldjobs={p['id']+'/'+k for p in queue['packages'] for k in p['jobs']}
    # No theorem promotion: all new goals, candidate packets and review gates are OPEN.
    goals=[
      node('B0_MINIMUM_SOURCE_UPPER','Prove R_fin<=0 for every minimum RNS counterexample at the same complete clean centre used for the reviewed positive lower bound.',
           boundary='Universal target, not an established inequality. Retain all factors, residue degrees, finite marks and infinity corrections.',evidence_refs=['B0_GLOBAL_SIGN','B0_RNS_SOURCE_DEGREE_FILTER']),
      node('B0_RAMIFICATION_MODULE_VANISHING','Force I*T=0 on every actual polynomial plane Keller source, or at the minimum RNS scope with its explicit terminal adapter.',
           boundary='Finite generation, I-adic nilpotence and exact cycles do not prove vanishing. The new dictionary is author-only.',evidence_refs=['B0_COMPLETE_BOUNDARY_DEFECT']),
      node('B0_FINITE_TERMINAL_COVER','Construct an exhaustive finite structural cover of all minimum RNS counterexamples, or a lawful well-founded reduction into one fixed such cover.',
           boundary='An alternative to the global upper route, never its prerequisite. Overlap is allowed; all internal unbounded parameters must remain quantified.'),
      node('B0_UNIFORM_TERMINAL_EXCLUSION','Exclude every template of the exact finite cover uniformly in all remaining source parameters.',
           boundary='A list of fixed-N or bounded-degree certificates is not this theorem.'),
      node('B0_Q1_UNIFORM_EXTRACTION','Extract an arbitrary-N source theorem, lawful descent or finite terminal cover from the full q=1 equations.',
           boundary='N=1/N=2 author packets require independent review; generic recentering does not preserve N automatically.',evidence_refs=['B0_Q1_EXACT_INITIAL_RING']),
      node('B0_ONE_SIDED_UNIFORM_EXTRACTION','Control the whole q>=2 y-pole/x-zero extension family, including all source-realizable cancellations and residue degrees.',
           boundary='Exact all-Phi initial algebra supplies a necessary selector, not an aggregate upper bound.',evidence_refs=['B0_GENERAL_PHI_EXACT_INITIAL_RING']),
      node('B0_DIRECT_TERMINAL_AUDIT','Reconstruct each conditional source-to-inverse implication at the exact scope of its hypothetical universal closing law; no additional descent follows a contradiction to minimality.',
           boundary='OPEN composition audit; the universal closing law is missing. Independent review is required before a route is certified.',evidence_refs=['RNS_SCOPE_ASSEMBLY','UFC_MU_ONE_TERMINAL_INVERSE']),
      node('B0_RAMIFICATION_DICTIONARY_AUTHOR_20261003','Author packet: M_ram=I*T has all missing (e-1)f lengths, a pure codimension-one cycle and a clean-centre dictionary to R_fin.',
           boundary='No vanishing theorem, no new source exclusion, no independent mathematical review. The purity terminal adapter imports a classical theorem at stated hypotheses.',files=[PROOF,PROOF.replace('result.md','verify.py'),PROOF.replace('result.md','checks.json'),PROOF.replace('result.md','freeze.json')],review='pending',evidence_refs=['B0_COMPLETE_BOUNDARY_DEFECT'])]
    reviews=[
      ('Q1_N1','q1-n1',CAND+'projectable-euler-20261002/result.md','Reconstruct the projectable inverse and the full N=1 source adapter; check all four identities and every resonance.'),
      ('COORDINATE_INFINITY','coordinate-infinity',CAND+'edge-valuation-20261002/result.md','Reconstruct the changed valuation, complete initial field, critical stabilizer and every high-root extension contribution.'),
      ('Q1_N2','q1-n2',CAND+'linear-euler-fibre-20261003/result.md','Separate the complete-fibre bound from its conditional high-root corollary; check the same full retained centre and arbitrary coefficient degrees.'),
      ('EDGE_PASSPORT','edge-passport',CAND+'edge-monodromy-20261002/result.md','Check the exact one-variable passport theorem and its primary-source adapter; do not assert sufficiency for a Keller source.'),
      ('RADIAL_AUDIT','radial',EULER+'all-source-audit-20261003/result.md','Reconstruct pole growth, reflexive exhaustion and locally finite part; preserve the failed stabilization implication.'),
      ('DIAGONAL_AUDIT','diagonal',EULER+'diagonal-audit-20261003/result.md','Reconstruct the diagonal idempotent and every failed tensor/completion and residue inference at its exact scope.'),
      ('RAMIFICATION_DICTIONARY','ramification-dictionary',PROOF,'Reconstruct I*T, purity, the clean-centre length and the finite-normalizer purity adapter independently from the frozen inputs.')]
    for suffix,short,path,task in reviews:
        goals.append(node('B0_REVIEW_'+suffix,'Fresh independent mathematical reconstruction of '+path,
           boundary='A completed review job does not accept this gate. Only controller promotion after an actual independent scoped pass can set gate_accepted.',
           gate_accepted=False,review='pending',files=[path]))
    # Preserve every existing record and add goals at the end of the nodes section.
    start=graph_text.index('\nnodes:\n')+len('\nnodes:\n')
    tail=re.search(r'^[A-Za-z_][A-Za-z0-9_-]*:',graph_text[start:],flags=re.M)
    stop=start+tail.start() if tail else len(graph_text)
    graph_text=graph_text[:stop]+dump(goals)+graph_text[stop:]
    for id in ['B0_NEW_GLOBAL_INPUT','RNS_SCOPE_ASSEMBLY']:
        n=copy.deepcopy(oldnodes[id])
        if id=='B0_NEW_GLOBAL_INPUT':
            n['next_test']='Follow docs/research-programme.md. Seek the universal marked upper law or an actual vanishing mechanism for the ramification part I*T; keep finite structural coverage as an alternative. Review author packets before consumption. Do not repeat fixed sectors or finite-lattice/idempotent shortcuts.'
            n.setdefault('files',[]).append('docs/research-programme.md')
        else:
            n['statement']='Audit the universal minimum-RNS source-to-inverse composition. A universal same-centre contradiction requires no subsequent descent; a transformation-based alternative must prove its own termination.'
            n['next_test']='After a reviewed universal closing law, combine it with the same-centre positive lower bound and minimum-counterexample entrance; audit all source hypotheses and inverse identities. Do not demand a separate N-descent after this contradiction.'
        graph_text=node_replace(graph_text,n)
    g=load(graph_text)
    routes=copy.deepcopy(g.get('routes',{}))
    additions={
      'B0_DIRECT_GLOBAL_UPPER_20261003':{'goal':'INVERSE_THEOREM','scope':'Every minimum RNS counterexample; identical complete clean centre.','logical_status':'candidate-unreviewed','requires':{'all':['B0_MINIMUM_SOURCE_UPPER','B0_DIRECT_TERMINAL_AUDIT']}},
      'B0_RAMIFICATION_VANISHING_20261003':{'goal':'INVERSE_THEOREM','scope':'Original whole-plane source, or explicitly audited minimum-RNS scope.','logical_status':'candidate-unreviewed','requires':{'all':['B0_RAMIFICATION_MODULE_VANISHING','B0_REVIEW_RAMIFICATION_DICTIONARY','B0_DIRECT_TERMINAL_AUDIT']}},
      'B0_FINITE_STRUCTURAL_COVER_20261003':{'goal':'INVERSE_THEOREM','scope':'One exhaustive finite cover and uniform exclusions of all its templates.','logical_status':'candidate-unreviewed','requires':{'all':['B0_FINITE_TERMINAL_COVER','B0_UNIFORM_TERMINAL_EXCLUSION','B0_DIRECT_TERMINAL_AUDIT']}}}
    for key,val in additions.items():
        if key in routes: raise ValueError('Existing route collision')
        routes[key]=val
    if 'routes' in g:
        graph_text,n=re.subn(r'^routes:\s*\n.*?(?=^[A-Za-z_][A-Za-z0-9_-]*:|\Z)',lambda _:dump({'routes':routes}),graph_text,flags=re.M|re.S)
        if n!=1: raise ValueError('Bad routes anchor')
    else: graph_text+='\n'+dump({'routes':routes})
    meta=dict(date='2026-10-03',base=BASE,path='docs/research-programme.md',method=TAG,
       outcome='Added an author-only ramification-cycle dictionary and independent review gates; no mathematical promotion. Universal upper/vanishing and finite structural cover are alternatives.',
       admission='B0 prior stays 5; all other priors remain zero. Preserve old IDs and frozen ownership, hold stale discovery and enforce structural contracts; underfill is allowed.',
       next='Independent reconstruction and source-global comparison/sign mechanisms; finite probes must test named uniform claims.',
       proof_status='JC2_RESOLUTION and INVERSE_THEOREM remain OPEN; no universal vanishing or sign law proved.')
    replacement=''.join('  '+line+'\n' for line in dump({'last_strategy_round':meta}).splitlines())
    graph_text,n=re.subn(r'^  last_strategy_round:\s*\n.*?(?=^  [A-Za-z_][A-Za-z0-9_-]*:|^[A-Za-z_][A-Za-z0-9_-]*:|\Z)',lambda _:replacement,graph_text,flags=re.M|re.S)
    if n!=1: raise ValueError('Bad strategy metadata anchor')
    write(graph_path,graph_text)
    # Hold stale B0 discovery without deleting jobs or interpreting their mathematical outcome.
    held=[]
    for pack in queue['packages']:
        if pack['consumer']=='B0_NEW_GLOBAL_INPUT':
            for key,raw in list(pack['jobs'].items()):
                item={'task':raw} if isinstance(raw,str) else copy.deepcopy(raw)
                if item.get('state','open') in {'open','narrowed'}:
                    item['state']='blocked'
                    item['scheduling_hold']='2026-10-03 structural replenishment; preserve any frozen running packet, no fresh dispatch without a new structural contract. Not a theorem refutation.'
                    pack['jobs'][key]=item; held.append(pack['id']+'/'+key)
        if pack['id']=='rns-application':
            for key in ['descent-apply','termination-apply']:
                if key in pack['jobs']:
                    raw=pack['jobs'][key]; item={'task':raw} if isinstance(raw,str) else copy.deepcopy(raw)
                    item['state']='blocked';item['note']='Alternative-only: needed if a future closing argument transforms sources. Not an extra requirement after a universal contradiction on a minimum counterexample.'
                    pack['jobs'][key]=item
    globaljobs={
      'ramification-dictionary':{},
      'trace-form-extension':job('Test a whole-source extension constraint on the finite-normalizer trace pairing and multiplication by the ORIGINAL x,y; construct the comparison map before applying duality.',
           'A checked comparison of the trace-dual lattice with both source-coordinate multiplications constrains the ramification cycle beyond its known length identity.',
           'Supply an actual global upper restriction, or return the precise extension obstruction; do not rerun scalar Fitting or different identities.',
           'The proposed map is undefined at an omitted prime, or the conclusion is only the existing positive discriminant cycle.'),
      'complete-infinity-functional':job('Construct and test an infinity-corrected functional on the complete same-centre cusp normalization using both output equations; retain every singular and cross-factor term.',
           'A source-derived complete adjunction/residue functional bounds the marked finite ramification from above uniformly.',
           'Produce the missing sign after all infinity corrections, or an explicit whole-source obstruction to the candidate functional.',
           'Dropping an infinity term predicts a false vanishing on a polynomial triangular automorphism.'),
      'whole-plane-extension-class':job('Write the exact extension maps for A inside S and their boundary principal parts under BOTH target translations; test whether polynomial source generators impose a new multiplicative constraint.',
           'A specific source-produced extension class constrains I*T without assuming stability of A, I, or a finite quotient.',
           'Identify a new original-plane condition absent from the Laurent controls; a compatible diagram alone is no gain.',
           'A derivative is assigned to a quotient with unstable denominator, or the candidate repeats ordinary de Rham acyclicity.'),
      'trace-hostile-control':job('Test the named trace-form comparison against the full-J Laurent normalization, unramified omissions and genuine whole-plane automorphisms; list exactly which hypotheses each control lacks.',
           'The trace-form comparison survives controls at its exact declared source premises.',
           'Falsify one named global claim before further investment; no descendant profile searches.',
           'A punctured-plane control is falsely described as an all-hypotheses counterexample to JC2.',kind='falsifier',tests_claim=PREFIX+'/trace-form-extension'),
      'functional-hostile-control':job('Test the named complete-infinity functional on triangular automorphisms with arbitrarily high degree and on all retained finite and infinite residue terms.',
           'The proposed infinity correction survives exact automorphism mutations in arbitrary degree.',
           'Find a missing term or support premise in one specified global theorem, not enumerate sources.',
           'A finite successful sample is used to claim the uniform sign.',kind='falsifier',tests_claim=PREFIX+'/complete-infinity-functional'),
      'terminal-composition':job('Compose an independently accepted universal law with its exact source adapter and the inverse terminal theorem; check the four identities without inserting unnecessary descent.',
           'An actually accepted universal closing law resolves the unrestricted target at its full scope.',
           'Close the final composition only after the mathematical premise exists.',
           'A selected profile or an unreviewed author dictionary is consumed as a universal premise.',requires=['B0_MINIMUM_SOURCE_UPPER'])}
    globaljobs['ramification-dictionary']=job('Construct the actual module dictionary from the complete boundary defect to marked finite ramification, preserving all omitted primes.',
        'I*T has the full (e-1)f cycle and the stated clean-centre and purity adapters.',
        'Exact interface only; the universal vanishing obligation is unchanged.',
        'A hidden codimension-two submodule or unsupported clean specialization breaks the dictionary.',candidate=PROOF)
    globaljobs['ramification-dictionary'].update(state='done',result=PROOF,review='pending',outcome='Author construction, 421 exact finite controls. Independent mathematical review NOT RUN. No canonical promotion.')
    globaljobs['terminal-composition'].pop('requires',None)
    globaljobs['terminal-composition']=job('Independently reconstruct the three conditional source-to-inverse implication schemas from the exact minimum RNS entrance, same-centre lower bound, purity adapter and four-identity terminal. Prove the implications without assuming any missing upper or vanishing law true.', 'Each of the three stated universal closing premises implies the immutable target at its exact source scope.', 'One-time conditional composition audit; no closure or independent review of the missing premises is inferred.', 'A narrower source scope, changed centre or unreviewed purity adapter is silently substituted; a transformation route omits its own well-foundedness.', note='Audit the conditional consumer now. B0_DIRECT_TERMINAL_AUDIT can be accepted only after fresh independent review; every closing-law node remains separately OPEN.')
    for key in ['trace-form-extension','whole-plane-extension-class']:
        globaljobs[key]['requires']=['B0_REVIEW_RAMIFICATION_DICTIONARY']
    for key in ['trace-hostile-control','functional-hostile-control']:
        globaljobs[key]['state']='blocked'
        globaljobs[key]['note']='Unblock only after the named theorem owner freezes a concrete candidate map or formula; the queue title is not a testable conjecture.'
    queue['packages'].append(dict(id='structural-global-20261003',target='Obtain a genuine original-source ramification upper law or a precisely scoped failed comparison.',consumer='B0_NEW_GLOBAL_INPUT',falsifier='A finite object, scalar identity or selected sector replaces the missing universal upper law.',inputs=['B0_COMPLETE_BOUNDARY_DEFECT','B0_RAMIFICATION_DICTIONARY_AUTHOR_20261003'],jobs=globaljobs))
    reviewjobs={}
    for suffix,short,path,task in reviews:
        reviewjobs[short]=job(task+' Freeze the exact inputs and return an independent reconstruction, first gap, or narrower corrected statement.',
            'The precise candidate is independently reconstructed at its stated hypotheses.',
            'Enable only the corresponding reviewed consumer; job completion is not gate acceptance.',
            'Unreviewed sibling mathematics, finite tests or agreement with the author substitutes for reconstruction.',kind='review',candidate=path,review_policy='fresh-independent-Sol',review_gate='B0_REVIEW_'+suffix)
    queue['packages'].append(dict(id='structural-reviews-20261003',target='Independently reconstruct seven exact author packets before any canonical consumption.',consumer='B0_NEW_GLOBAL_INPUT',falsifier='An author proof is promoted because its job finished or its checks passed.',jobs=reviewjobs))
    s='B0/structural-extraction-20261003/'
    sjobs={
      'q1-symbolic-recurrence':job('Derive one source-faithful recurrence or termination theorem for arbitrary N from the complete q=1 equations; isolate every numerical use in the reviewed N=1 and N=2 arguments.',
          'The whole q=1 family admits a uniform obstruction or an explicitly well-founded source reduction.',
          'Discharge arbitrary N rather than append the next fixed-N exclusion.',
          'A recentering changes N, an unbounded exception is introduced, or only a finite prefix is controlled.',requires=['B0_REVIEW_Q1_N1','B0_REVIEW_Q1_N2','B0_REVIEW_COORDINATE_INFINITY']),
      'q1-n3-falsifier':job('Use N=3 only to test the named symbolic recurrence against its complete coefficient and source-admission conditions; report the symbolic failure step, not a standalone exclusion.',
          'The proposed all-N recurrence survives its first structurally distinct test.',
          'One targeted falsifier for the arbitrary-N theorem; no N=4 descendants.',
          'The task grows into a fixed-N census without repairing the named theorem.',kind='falsifier',tests_claim=s+'q1-symbolic-recurrence',requires=['B0_REVIEW_Q1_N1','B0_REVIEW_Q1_N2','B0_REVIEW_COORDINATE_INFINITY']),
      'one-sided-signature':job('Determine whether a finite labelled signature for every q>=2 y-pole/x-zero extension preserves both-output source realizability and bounds its entire residue-weighted contribution.',
          'The all-Phi one-sided family admits a uniform structural reduction retaining every cancellation and marking.',
          'Remove q dependence by a theorem, or identify the exact unbounded parameter that obstructs compression.',
          'A tuple is encoded by one integer, or formal valuations are treated as actual source realizations.'),
      'one-sided-falsifier':job('Test the named one-sided signature under changes of residue degree, root cancellation and common-image attachment, retaining the complete polynomial source hypotheses.',
          'The proposed signature neither loses source data nor hides an unbounded attachment parameter.',
          'Falsify the named uniform signature claim; no isolated q=2 or q=3 exclusion campaign.',
          'Unrelated local controls are glued into a synthetic Keller source.',kind='falsifier',tests_claim=s+'one-sided-signature'),
      'lawful-order':job('Construct or refute an explicit well-founded order on proposed same-source reductions; verify polynomiality, field maps and noninverse transport for every allowed move.',
          'Every admitted reduction strictly decreases a specified well-founded measure without losing a source hypothesis.',
          'Turn an infinite family into induction only with genuine legal reductions.',
          'A birational pole chart or field-changing move is asserted to preserve the counterexample property.'),
      'exhaustive-cover':job('After genuine uniform reduction theorems are reviewed, prove that their exact finite terminal templates cover every minimum source; include all exceptional branches and overlaps.',
          'One fixed finite cover is exhaustive for the full minimum-source domain.',
          'Supply unavoidability separately from the individual template exclusions.',
          'The finite list is inferred from tested examples or omits a remaining parameter.',requires=['B0_Q1_UNIFORM_EXTRACTION','B0_ONE_SIDED_UNIFORM_EXTRACTION']),
      'all-template-exclusions':job('After an exhaustive finite cover is independently accepted, prove every terminal template impossible uniformly in its internal unbounded parameters.',
          'All templates of the accepted cover are excluded at their exact source scopes.',
          'Close the structural alternative without making it a prerequisite of the global sign route.',
          'A three-or-more label disguises infinitely many unproved component cases.',requires=['B0_FINITE_TERMINAL_COVER'])}
    for key in ['q1-n3-falsifier','one-sided-falsifier']:
        sjobs[key]['state']='blocked'
        sjobs[key]['note']='Unblock only after the named uniform theorem owner freezes a concrete recurrence/signature and its source adapter; do not start an unguided profile search.'
    queue['packages'].append(dict(id='structural-extraction-20261003',target='Extract uniform theorems, an exhaustive finite cover or legal well-founded descent; never enumerate parameter values.',consumer='B0_NEW_GLOBAL_INPUT',falsifier='A source-dependent finite construction is passed off as a uniform finite terminal theorem.',inputs=['B0_Q1_EXACT_INITIAL_RING','B0_GENERAL_PHI_EXACT_INITIAL_RING'],jobs=sjobs))
    # Re-emit this one execution queue; mathematical evidence files are untouched.
    write(queue_path,dump(queue))
    bank=read('docs/lane-queue.yaml')
    write('docs/lane-queue.yaml','# 2026-10-03 structural replenishment: priors reassessed and unchanged.\n# See docs/research-programme.md; no percentages, quotas or capacity filler.\n'+bank)
    plan=read('PLAN.md').rstrip()+'\n\nProof strategy: `docs/research-programme.md`. Capacity is a ceiling, not a\nrequirement to invent work. Dispatch launches nothing; observe runtime ownership\nbefore assigning any proposed capsule.\n'
    write('PLAN.md',plan)
    rules=read('docs/agent/rules.md').rstrip()+"""\n\n## Whole-source structural extraction\n\nFollow `docs/research-programme.md` and its primary-source strategy audit. Every\nnew runnable B0 discovery job must have a `structural_contract` with exactly `kind`,\n`claim`, `quantifiers`, `gain`, `failure`. Kinds are theorem, review or falsifier.\nThe declaration is an admission safeguard, not a proof or another scheduler score.\nA finite probe names `tests_claim` in the same consumer; it cannot spawn another\nprobe. Review consumption requires a mathematical gate, never merely `after`\na completed review job. Preserve the independent reviewer and frozen-input rule.\n\nA universal marked upper law, ramification-module vanishing, and a finite\nexhaustive structural cover are alternative mechanisms. Do not make classification\na mandatory prerequisite of a direct global contradiction. Cover exhaustiveness\nand all-template exclusion are separate obligations. Overlap is allowed. No\nnumber of green fixed sectors supplies either obligation. A source-dependent\nfinite filtration and a smaller notation tuple are not quantifier removal.\n\nAfter a universal contradiction on a minimum counterexample, no additional\ndescent or termination is required. Transformation-based alternatives must\nprove their own well-founded decrease and source/noninverse transport. Hold\nold discovery without deleting evidence or interrupting frozen running packets.\nObserve runtime before launching; deliberate underfill is preferable to filler.\n"""
    write('docs/agent/rules.md',rules)
    scheduler=read('scripts/lane_queue.py')
    scheduler=exactly_once(scheduler,'        errors += self.globality.validate()','        errors += self.globality.validate()\n        from structural_admission import validate_b0\n        errors += validate_b0(self)')
    scheduler=exactly_once(scheduler,'        why = self.globality.problems(job)', '        why = self.globality.problems(job)\n        from structural_admission import problems as structural_problems\n        why += structural_problems(self, job)')
    write('scripts/lane_queue.py',scheduler)
    # Fixed stale current-role wording only; historical Luna review provenance unchanged.
    agents=read('AGENTS.md').replace('Each Luna lead owns exactly one proof consumer','Each Sol lead owns exactly one proof consumer').replace('fresh independent Luna review before controller','fresh independent Sol review before controller')
    write('AGENTS.md',agents)
    updated=load(read(graph_path)); newindex={n['id']:n for n in updated['nodes']}
    assert all(newindex[k]['status']==v['status'] for k,v in oldnodes.items())
    assert all(not n.get('gate_accepted',False) for n in goals)
    assert read('docs/target.md')==immutable
    newjobs={p['id']+'/'+k for p in load(read(queue_path))['packages'] for k in p['jobs']}
    assert oldjobs<=newjobs
    oldpriors=load(base_read('docs/lane-queue.yaml'))['leverage_prior']
    assert load(read('docs/lane-queue.yaml'))['leverage_prior']==oldpriors
    result={'base':BASE,'new_open_nodes':len(goals),'new_packages':3,'new_jobs':21,
            'held_existing_jobs':held,'old_statuses_preserved':True,'old_job_ids_preserved':True,
            'immutable_target_unchanged':True,'priors_unchanged':True,
            'independent_mathematical_review':'NOT RUN','JC2':'OPEN'}
    print(json.dumps(result,indent=2))

if __name__=='__main__': main()
