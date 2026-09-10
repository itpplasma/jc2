"""Bounded heuristic row-template mining over exact finite parameter algebras.

No candidate acceptance and no universal theorem from a fitted template.
Only rows vary: all 12 effective Magnus columns and the fixed column remain.
"""
import argparse
from collections import defaultdict, Counter
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import random
import signal
import sys
import time

sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'exceptional-locus'))
import full_tail_locus as ft
from flint import nmod_poly as NP

def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def label(t):
    k,c=t
    return str(c) if not k else (('b' if k==1 else f'{k}b')+(f'{c:+}' if c else ''))
def canonical(ts): return tuple(sorted(set(tuple(t) for t in ts)))
def rows(ts,beta): return [k*beta+c for k,c in ts]

def seed_templates(certificates,training_hashes):
    seeds=[canonical([(0,i) for i in range(1,8)]+[(k,0) for k in range(1,6)]+[(0,13)])]
    seeds += [canonical([(0,i) for i in range(1,8)]+[(k,0) for k in range(1,6)]+[(1,c)]) for c in range(1,8)]
    counts=Counter()
    for path in certificates:
        try: data=json.loads(path.read_text())
        except (ValueError,OSError): continue
        # Learned seeds may use training artifacts only. Heldout configurations
        # must not influence even the initial candidate inventory.
        if data.get('source_sha256') not in training_hashes:continue
        for r in data.get('results',[]):
            rr=r.get('selected_rows',[])
            if len(rr)!=13: continue
            beta=next((b for b in (9,11) if all(k*b in rr for k in range(1,6))),None)
            if beta:
                t=canonical([(v//beta,0) if v%beta==0 else (0,v) for v in rr])
                seeds.append(t);counts[tuple(label(v) for v in t)]+=1
    return list(dict.fromkeys(seeds)), [{'template':list(k),'saved_certificates':v} for k,v in counts.items()]

def highzero(data,factor):
    f=list(map(Fraction,factor['factor']))
    if all(not Fraction(v) for v in data['base']+data['direction']): return True
    if len(f)==2 and f[1]:
        root=-f[0]/f[1]
        return all(Fraction(a)+root*Fraction(b)==0 for a,b in zip(data['base'],data['direction']))
    return False

def load_loci(paths,max_loci,seed):
    groups=defaultdict(list);seen=set();skipped=Counter()
    for path in sorted(set(paths)):
        try: data=json.loads(path.read_text())
        except (ValueError,OSError): continue
        required=('alpha','beta','a','b','base','direction','factors')
        if not isinstance(data,dict) or any(k not in data for k in required):
            skipped['incomplete_metadata']+=1;continue
        if data.get('status')!='PROJECTED_LOCUS_COMPUTED':
            skipped['incomplete_or_noncompleted_status']+=1;continue
        if len(data['base'])!=6 or len(data['direction'])!=6:
            skipped['invalid_high_support']+=1;continue
        cfg=tuple(data[k] for k in ('alpha','beta','a','b'))
        thin={k:data[k] for k in ('alpha','beta','a','b','base','direction')}
        if 'provenance' in data:thin['provenance']=data['provenance']
        source_hash=None
        for i,f in enumerate(data.get('factors',[])):
            if not isinstance(f,dict) or 'factor' not in f:
                skipped['incomplete_factor']+=1;continue
            if highzero(data,f): skipped['highzero']+=1;continue
            if f.get('remaining_common_degree')!=1:
                skipped['nonlinear_or_unresolved']+=1;continue
            if 'common_polynomial_y' not in f:
                skipped['incomplete_factor']+=1;continue
            fthin={k:f[k] for k in ('factor','remaining_common_degree','common_polynomial_y')}
            key=hashlib.sha256(json.dumps([cfg,data['base'],data['direction'],fthin],sort_keys=True).encode()).hexdigest()
            if key in seen: continue
            seen.add(key)
            if source_hash is None:source_hash=digest(path)
            groups[cfg].append({'path':str(path),'source_sha256':source_hash,'factor_index':i,
                                'configuration':cfg,'key':key,'data':thin,'factor':fthin})
    # Round-robin configurations, not a same-configuration prefix.
    rng=random.Random(seed)
    cfgs=sorted(groups);rng.shuffle(cfgs)
    for g in groups.values(): rng.shuffle(g)
    selected=[]
    while len(selected)<max_loci and any(groups.values()):
        for cfg in cfgs:
            if groups[cfg] and len(selected)<max_loci: selected.append(groups[cfg].pop())
    actual=sorted({l['configuration'] for l in selected})
    rng.shuffle(actual)
    held=set(actual[-max(1,len(actual)//3):]) if len(actual)>1 else set()
    for l in selected:l['split']='heldout' if l['configuration'] in held else 'training'
    return selected,dict(skipped)

def square(locus,template):
    rr=rows(template,locus['configuration'][1])
    if len(rr)!=13 or len(set(rr))!=13 or min(rr)<1 or max(rr)>len(locus['matrix']): return None
    return [locus['matrix'][r-1] for r in rr]

def score(loci,template,cache):
    hits=rank=0
    for l in loci:
        key=(l['key'],template)
        if key not in cache:
            mat=square(l,template)
            out=ft.full_rank(mat,l['q']) if mat else {'rank':0,'determinant_unit':False}
            cache[key]=(bool(out.get('determinant_unit')),out.get('rank',0))
        yes,r=cache[key];hits+=yes;rank+=r
    cost=sum(abs(c) if k else max(0,c-7) for k,c in template)
    return hits*10000+rank*10-cost/100, hits,rank

def certificate(locus,template):
    """Gauss-Jordan certificate, replayed by the independent equation M*B=I."""
    M=square(locus,template)
    if M is None:return {'status':'INVALID_RESOLVED_ROWS'}
    q=locus['q'];p=q.modulus();zero=NP([],p);one=NP([1],p)
    work=[r[:]+[one if i==j else zero for j in range(13)] for i,r in enumerate(M)]
    det=one
    for j in range(13):
        pivot=next((i for i in range(j,13) if work[i][j] and work[i][j].gcd(q).degree()==0),None)
        if pivot is None:return {'status':'UNRESOLVED_NONUNIT_PIVOT','column':j}
        if pivot!=j:work[pivot],work[j]=work[j],work[pivot];det=-det
        value=work[j][j];det=det*value%q;inv=ft.inverse(value,q)
        work[j]=[v*inv%q for v in work[j]]
        for i in range(13):
            if i==j:continue
            value=work[i][j]
            if value:work[i]=[(v-value*w)%q for v,w in zip(work[i],work[j])]
    B=[r[13:] for r in work]
    for i in range(13):
        for j in range(13):
            total=zero
            for k in range(13):total=(total+M[i][k]*B[k][j])%q
            if total!=(one if i==j else zero):raise ArithmeticError('inverse certificate failed')
    g,u,v=det.xgcd(q)
    if g.degree()!=0:raise ArithmeticError('determinant not a unit')
    invg=pow(int(g[0]),-1,p);u*=invg;v*=invg
    if det*u+q*v!=one:raise ArithmeticError('Bezout identity failed')
    return {'status':'EXACT_GOOD_PRIME_UNIT_MINOR_REPLAYED','prime':p,
            'source':locus['path'],'source_sha256':locus['source_sha256'],'factor_index':locus['factor_index'],
            'configuration':list(locus['configuration']),'split':locus['split'],
            'parameter_degree':q.degree(),'rows':rows(template,locus['configuration'][1]),
            'determinant':[int(v) for v in det.coeffs()],
            'bezout_u':[int(v) for v in u.coeffs()],'bezout_v':[int(v) for v in v.coeffs()],
            'inverse':[[[int(c) for c in f.coeffs()] for f in row] for row in B],
            'scope':'only this exact saved factor and parameter relation; no universal template claim'}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--input',action='append',default=[])
    ap.add_argument('--source-dir',type=Path)
    ap.add_argument('--certificate-dir',type=Path,default=ROOT/'continuation')
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--seconds',type=int,default=1800)
    ap.add_argument('--seed',type=int,default=1)
    ap.add_argument('--max-loci',type=int,default=8)
    ap.add_argument('--prime',type=int,default=65521)
    args=ap.parse_args()
    if args.seconds<5:ap.error('budget must be at least five seconds')
    if args.prime<1000 or any(args.prime%d==0 for d in range(2,math.isqrt(args.prime)+1)):
        ap.error('use a verified prime greater than the series truncation degrees')
    paths=[Path(v) for v in args.input]
    if args.source_dir:paths+=list(args.source_dir.glob('line-*.json'))
    started=time.monotonic();rng=random.Random(args.seed)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    loci,skipped=load_loci(paths,args.max_loci,args.seed)
    ready=[];errors=[]
    for l in loci:
        try:
            q,y,f,mat=ft.make_matrix(l['data'],l['factor'],args.prime)
            l.update(q=q,matrix=mat);ready.append(l)
        except ValueError as e:errors.append({'key':l['key'],'status':'UNRESOLVED_BAD_PRIME','reason':str(e)})
    train=[l for l in ready if l['split']=='training'];held=[l for l in ready if l['split']=='heldout']
    training_hashes={l['source_sha256'] for l in train}
    training_hashes.update(l['data'].get('provenance',{}).get('raw_source_sha256') for l in train)
    seeds,seed_evidence=seed_templates(args.certificate_dir.rglob('*.full-tail.json'),training_hashes)
    report={'schema':'jc2-proof-template-miner/1','seed':args.seed,'prime':args.prime,
            'miner_sha256':digest(__file__),'matrix_compiler_sha256':digest(ft.__file__),
            'skipped':skipped,'errors':errors,'saved_template_seeds':seed_evidence,
            'seed_policy':'fixed preregistered row templates plus TRAINING-source certificate seeds only',
            'training_configurations':sorted({l['configuration'] for l in train}),
            'heldout_configurations':sorted({l['configuration'] for l in held}),
            'generalization_status':'CONFIGURATION_SEPARATED_EVALUATION_NOT_BLIND' if held else 'NO_DISTINCT_HELDOUT_CONFIGURATION_AVAILABLE',
            'evaluation_note':'heldout not scored during optimization; fixed priors were informed by earlier axis5 work, so this is not blind generalization',
            'scope':'heuristic certificate discovery; exact replay only proves listed saved factors'}
    if not train:
        report['status']='UNRESOLVED_NO_TRAINING_LOCUS';args.output.write_text(json.dumps(report,indent=2)+'\n');return
    cache={};pool=[(0,j) for j in range(1,19)]+[(k,c) for k in range(1,6) for c in range(-3,4)]
    best=max(seeds,key=lambda t:score(train,t,cache)[0]);current=best
    best_score=score(train,best,cache);current_score=best_score
    changes=[];iterations=0
    # Reserve a substantial final window for independent inverse/Bezout replay.
    deadline=started+max(1,args.seconds-min(60,args.seconds//3))
    while time.monotonic()<deadline:
        trial=list(current);trial[rng.randrange(13)]=rng.choice(pool);trial=canonical(trial)
        if len(trial)!=13:continue
        value=score(train,trial,cache);iterations+=1
        temperature=max(.1,20*(deadline-time.monotonic())/max(1,deadline-started))
        if value[0]>=current_score[0] or rng.random()<math.exp(max(-700,(value[0]-current_score[0])/temperature)):
            current,current_score=trial,value
        if value>best_score:
            best,best_score=trial,value
            changes.append({'iteration':iterations,'template':[label(t) for t in best],
                            'training_unit_minors':value[1],'training_rank_sum':value[2]})
        if iterations%100==0:
            checkpoint=dict(report,status='MINING_CHECKPOINT',best_template=[label(t) for t in best],
                            iterations=iterations,training_unit_minors=best_score[1])
            args.output.write_text(json.dumps(checkpoint,indent=2)+'\n')
    # Heldout loci have not participated in the objective or template selection.
    held_score=score(held,best,cache) if held else (0,0,0)
    certificates=[]
    for l in ready:
        certificates.append(certificate(l,best))
    report.update(status='BOUNDED_MINING_COMPLETE',template=[label(t) for t in best],
                  template_pairs=[list(t) for t in best],iterations=iterations,
                  training_loci=len(train),training_unit_minors=best_score[1],
                  heldout_loci=len(held),heldout_unit_minors=held_score[1],
                  improvements=changes,certificates=certificates,
                  seconds=time.monotonic()-started,
                  prospective_proof='Show this full 13-column minor is a unit uniformly under explicitly generalized support and locus equations; presently OPEN.')
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ('status','template','iterations','training_loci','training_unit_minors','heldout_loci','heldout_unit_minors','seconds')}),flush=True)

if __name__=='__main__': main()
