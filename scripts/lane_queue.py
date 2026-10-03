"""Automatic 7x7 consumer-bundle scheduler. Proposes work; launches nothing."""
from __future__ import annotations
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import yaml
from w16_globality import Globality

OPEN = {'open', 'narrowed'}
JOB_STATES = OPEN | {'blocked', 'done', 'retired'}
FORBIDDEN = {'priority', 'rank', 'lane_rank', 'weight', 'score', 'success_probability'}


def load_yaml(path):
    class Unique(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            self.flatten_mapping(node); out = {}
            for k, v in node.value:
                key = self.construct_object(k, deep=deep)
                if key in out: raise ValueError(f'Duplicate YAML key {key!r} in {path}')
                out[key] = self.construct_object(v, deep=deep)
            return out
    data = yaml.load(Path(path).read_text(encoding='utf-8'), Loader=Unique)
    if not isinstance(data, dict): raise ValueError('Queue document must be a mapping')
    return data


class LaneQueue:
    def __init__(self, state):
        self.state, self.repo = state, state.repo
        self.policy = state.queue.get('execution', {})
        self.bank = load_yaml(self.repo / self.policy['bank'])
        self.priors = self.bank.get('leverage_prior', {})
        self.lanes, self.jobs = {}, {}
        for lid, rel in self.bank['lanes'].items():
            lane = load_yaml(self.repo / rel)
            if lane.get('id') != lid: raise ValueError('Lane ID/path mismatch: ' + lid)
            self.lanes[lid] = lane
            for pack in lane.get('packages', []):
                for short, raw in pack.get('jobs', {}).items():
                    job = {'task': raw} if isinstance(raw, str) else dict(raw)
                    key = f'{lid}/{pack["id"]}/{short}'
                    if key in self.jobs: raise ValueError('Duplicate job: ' + key)
                    job.update(id=key, lane=lid, package=pack['id'])
                    job.setdefault('state', 'open')
                    job['output'] = self.bank['output_prefix'].rstrip('/') + '/' + key
                    job['_package'], job['_lane'] = pack, lane
                    self.jobs[key] = job
        self.globality = Globality(self)

    @property
    def leads(self): return self.policy['leads']
    @property
    def workers_per_lead(self): return self.policy['workers_per_lead']

    def consumer(self, job): return job['_package']['consumer']

    def gates(self, job):
        p = job['_package']; out = list(p.get('requires', [])) + list(job.get('requires', []))
        if p.get('role') == 'application': out += list(self.state.get(p['consumer']).get('start_requires', []))
        return list(dict.fromkeys(out))

    def readiness(self, job):
        why = self.globality.problems(job)
        from structural_admission import problems as structural_problems
        why += structural_problems(self, job)
        if job['_lane'].get('state', 'available') in {'closed', 'parked'}: why.append('lane:' + job['_lane']['state'])
        if job['state'] not in OPEN: why.append('job:' + job['state'])
        why += ['gate:' + g for g in self.gates(job) if not self.state.accepted(g)]
        why += ['after:' + k for k in job.get('after', []) if k not in self.jobs or self.jobs[k]['state'] != 'done']
        why += ['covered:' + k for k in job.get('covered_by', []) if self.state.accepted(k)]
        return {'id': job['id'], 'lane': job['lane'], 'package': job['package'], 'consumer': self.consumer(job),
                'runnable': not why, 'blocked_by': why, 'state': job['state'], 'output': job['output']}

    def ready(self): return [self.readiness(self.jobs[k]) for k in sorted(self.jobs)]

    def _package_factor(self, job):
        siblings = [x for x in self.jobs.values() if x['lane']==job['lane'] and x['package']==job['package'] and x['id']!=job['id']]
        retired = sum(x['state']=='retired' for x in siblings)
        return 1 / (1 + 0.35*retired)

    def job_value(self, job):
        prior = self.priors[self.consumer(job)]
        state = 1.10 if job['state']=='narrowed' else 1.0
        review = 1.30 if job.get('candidate') or job.get('review_policy') else 1.0
        return prior * self._package_factor(job) * state * review

    def _bundle(self, consumer, pool, preferred_package=None, required_target=None, size=None):
        size = self.workers_per_lead if size is None else size
        candidates = [self.jobs[k] for k in pool if self.consumer(self.jobs[k]) == consumer]
        # U2 and U3 share a proof consumer, but never share an execution lead.
        groups = defaultdict(list)
        for job in candidates:
            groups[self.globality.target(job)].append(job)
        bundles = []
        for target, candidates in groups.items():
            if required_target is not None and target != required_target:
                continue
            if len(candidates) < size:
                continue
            by_package = defaultdict(list)
            for j in candidates:
                by_package[j['package']].append(j)
            def package_key(item):
                name, js = item
                vals = sorted((self.job_value(j) for j in js), reverse=True)[:size]
                affinity = int(bool(preferred_package and name == preferred_package))
                return (affinity, sum(vals) / len(vals), len(vals), name)
            anchor = max(by_package.items(), key=package_key)[0]
            chosen = sorted(by_package[anchor], key=lambda j: (self.job_value(j), j['id']), reverse=True)[:size]
            rest = sorted((j for j in candidates if j not in chosen),
                          key=lambda j: (self.job_value(j), j['id']), reverse=True)
            chosen += rest[:size-len(chosen)]
            bundles.append({'consumer': consumer, 'universal_target': target,
                            'anchor_package': anchor, 'jobs': chosen,
                            'raw_value': sum(self.job_value(j) for j in chosen)})
        return max(bundles, key=lambda b: (b['raw_value'], b['anchor_package'])) if bundles else None

    def validate(self):
        errors=[]; tasks={}; outputs=set(); consumers=set()
        allowed_policy={'bank','model','leads','workers_per_lead'}
        extras=set(self.policy)-allowed_policy
        if extras: errors.append('Unknown execution option(s): '+', '.join(sorted(extras)))
        if self.policy.get('model') not in {'Sol', 'Luna'} or self.policy.get('leads')!=7 or self.policy.get('workers_per_lead')!=7:
            errors.append('Execution requires a supported model with 7 leads x 7 workers')
        for lid,lane in self.lanes.items():
            if lane.get('state','available') not in {'available','closed','parked'}: errors.append(lid+': invalid lane state')
            for f in ('scope','baseline','parents','boundary'):
                if not lane.get(f): errors.append(lid+': missing '+f)
            for p in lane.get('packages',[]):
                if FORBIDDEN & set(p): errors.append(lid+'/'+p['id']+': manual priority field')
                for f in ('target','consumer','falsifier','jobs'):
                    if not p.get(f): errors.append(lid+'/'+p['id']+': missing '+f)
                consumers.add(p.get('consumer'))
                for ref in lane['parents']+p.get('inputs',[])+[p['consumer'],lane['goal']]:
                    try:self.state.get(ref)
                    except ValueError as e:errors.append(str(e))
        if set(self.priors) != consumers:
            errors.append('leverage_prior must list every and only package consumer')
        for c,v in self.priors.items():
            if not isinstance(v,int) or isinstance(v,bool) or not 0 <= v <= 5: errors.append(c+': leverage prior must be integer 0..5')
        for k,j in self.jobs.items():
            if j['state'] not in JOB_STATES: errors.append(k+': invalid state')
            if FORBIDDEN & set(j): errors.append(k+': manual priority field')
            if not isinstance(j.get('task'),str) or len(j['task'].split())<8: errors.append(k+': task too vague')
            norm=' '.join(j.get('task','').lower().split())
            if norm in tasks: errors.append(k+': duplicate task '+tasks[norm])
            tasks[norm]=k
            if j['output'] in outputs: errors.append(k+': output collision')
            outputs.add(j['output'])
            for gate in self.gates(j)+j.get('covered_by',[]):
                try:self.state.get(gate)
                except ValueError as e:errors.append(str(e))
            for dep in j.get('after',[]):
                if dep not in self.jobs: errors.append(k+': unknown prerequisite '+dep)
        errors += self.globality.validate()
        from structural_admission import validate_b0
        errors += validate_b0(self)
        return {'errors':errors,'lanes':len(self.lanes),'packages':sum(len(x.get('packages',[])) for x in self.lanes.values()),'jobs':len(self.jobs)}

    def capsule(self, key):
        if key not in self.jobs: raise ValueError('Unknown job: ' + key)
        j=self.jobs[key]; p,lane=j['_package'],j['_lane']; refs=list(dict.fromkeys(lane['parents']+p.get('inputs',[])+[p['consumer']]))
        ctx=[self.state.compact(r) for r in refs]; files=sorted(set(f for n in ctx for f in n.get('files',[])+([n['file']] if n.get('file') else [])))
        return {'job':{k:v for k,v in j.items() if not k.startswith('_')},'consumer':self.consumer(j),'consumer_leverage_prior':self.priors[self.consumer(j)],
                'lane_scope':lane['scope'],'package':{k:v for k,v in p.items() if k!='jobs'},'readiness':self.readiness(j),'current_graph_context':ctx,'evidence_files':files,
                'instruction':'Run only when readiness is true and runtime ownership is clear. Preserve frozen running work. Report the quantified claim before/after, exact gain or no gain, and next falsifier. No profile descendants or parent promotion.'}

    def runtime(self, path=None):
        if path is None:return {'observed':False,'running':[],'caps':{}}
        r=json.loads(Path(path).read_text(encoding='utf-8')); t=datetime.fromisoformat(r['observed_at'].replace('Z','+00:00'))
        if t.tzinfo is None or not -30 <= (datetime.now(timezone.utc)-t).total_seconds() <= 300: raise ValueError('Stale runtime')
        if len({x['job'] for x in r['running']}) != len(r['running']): raise ValueError('Duplicate runtime job')
        if len({x['agent'] for x in r['running']}) != len(r['running']): raise ValueError('Duplicate runtime agent')
        by_lead=defaultdict(set)
        targets=defaultdict(set)
        for x in r['running']:
            if x['job'] not in self.jobs: raise ValueError('Runtime job is not in current queue: '+x['job'])
            by_lead[x['lead']].add(self.consumer(self.jobs[x['job']]))
            targets[x['lead']].add(self.globality.target(self.jobs[x['job']]))
        if any(len(v)!=1 for v in by_lead.values()): raise ValueError('A lead cannot manage multiple consumers')
        if any(len(v)!=1 for v in targets.values()): raise ValueError('A lead cannot mix universal targets or old and new W16 work')
        for k,v in r.get('caps',{}).items():
            if k not in {'leads','workers_per_lead','workers_total'} or not isinstance(v,int) or isinstance(v,bool) or v<0: raise ValueError('Invalid runtime cap')
        r['observed']=True; return r

    def dispatch(self, runtime=None):
        r=runtime or self.runtime(); caps=r.get('caps',{})
        lead_cap=min(self.leads,caps.get('leads',self.leads)); worker_cap=min(self.workers_per_lead,caps.get('workers_per_lead',self.workers_per_lead)); total_cap=min(lead_cap*worker_cap,caps.get('workers_total',lead_cap*worker_cap))
        if worker_cap != self.workers_per_lead: raise ValueError('Scheduler requires 7 workers per lead; lower worker cap cannot preserve bundle coherence')
        running=r['running']; busy={x['job'] for x in running}; pool={x['id'] for x in self.ready() if x['runnable'] and x['id'] not in busy and self.priors[x['consumer']] > 0}
        waiting = {k: self.globality.runtime_waits(self.jobs[k], busy) for k in pool}
        waiting = {k: v for k, v in waiting.items() if v}
        pool -= set(waiting)
        proposed=[]; leaders=[]; consumer_leads=Counter(); by_running=defaultdict(list)
        for x in running: by_running[x['lead']].append(x)
        for lead,rows in by_running.items():
            c=self.consumer(self.jobs[rows[0]['job']]); consumer_leads[c]+=1; preferred=Counter(self.jobs[x['job']]['package'] for x in rows).most_common(1)[0][0]
            targets = {self.globality.target(self.jobs[x['job']]) for x in rows}
            if len(targets) != 1: raise ValueError('A lead cannot mix universal targets')
            target = next(iter(targets))
            drain = any(self.globality.problems(self.jobs[x['job']]) for x in rows)
            need=min(self.workers_per_lead-len(rows), max(0, total_cap-len(running)-len(proposed)))
            bundle=None if drain or need<=0 else self._bundle(c,pool,preferred,target,need)
            add=[] if not bundle else bundle['jobs']
            for j in add: pool.remove(j['id']); proposed.append(self._proposal(lead,j,c,bundle['anchor_package'],bundle['raw_value']/(1+0.75*(consumer_leads[c]-1))))
            leaders.append({'lead':lead,'consumer':c,'running':len(rows),'proposed':len(add),'anchor_package':preferred,'universal_target':target,'draining_frozen_work':drain})
        next_id=1
        while len(leaders)<lead_cap and len(running)+len(proposed)+self.workers_per_lead <= total_cap:
            bundles=[]
            for c in self.priors:
                b=self._bundle(c,pool)
                if b:
                    b['value']=b['raw_value']/(1+0.75*consumer_leads[c]);bundles.append(b)
            if not bundles: break
            b=max(bundles,key=lambda x:(x['value'],self.priors[x['consumer']],x['consumer']))
            prefix=self.policy['model'].lower()
            while any(x['lead']==f'{prefix}-lead-{next_id}' for x in leaders): next_id+=1
            lead=f'{prefix}-lead-{next_id}'; next_id+=1; consumer_leads[b['consumer']]+=1
            for j in b['jobs']:
                pool.remove(j['id']); proposed.append(self._proposal(lead,j,b['consumer'],b['anchor_package'],b['value']))
            leaders.append({'lead':lead,'consumer':b['consumer'],'running':0,'proposed':len(b['jobs']),'anchor_package':b['anchor_package'],'universal_target':b['universal_target'],'bundle_value':round(b['value'],4)})
        used=len(running)+len(proposed); target=lead_cap*self.workers_per_lead
        return {'target':'7 leads x 7 workers','runtime_observed':r['observed'],'observed_running':len(running) if r['observed'] else None,'leaders':leaders,'proposed':proposed,'proposed_count':len(proposed),
                'allocation_by_universal_target':dict(Counter(x['universal_target'] for x in proposed if x.get('universal_target'))),'runtime_waits':waiting,
                'allocation_by_consumer':dict(Counter(x['consumer'] for x in proposed)),'allocation_by_lane':dict(Counter(x['lane'] for x in proposed)),'unfilled_workers':max(0,min(target,total_cap)-used),'needs_replenishment':used < min(target,total_cap),'agents_launched':0}

    def _proposal(self,lead,j,consumer,anchor,bundle_value):
        return {'lead':lead,'consumer':consumer,'universal_target':self.globality.target(j),'anchor_package':anchor,'job':j['id'],'lane':j['lane'],'package':j['package'],'model':self.policy['model'],'output':j['output'],'job_value':round(self.job_value(j),4),'bundle_value':round(bundle_value,4)}

    def health(self, runtime=None):
        r=runtime or self.runtime(); d=self.dispatch(r); ready=Counter(x['consumer'] for x in self.ready() if x['runnable'])
        return {'target':'7 leads x 7 workers','universal_frontier':self.globality.frontier(),'leverage_prior':self.priors,'ready_by_consumer':dict(sorted(ready.items())),'dispatch_summary':{'leaders':d['leaders'],'allocation_by_consumer':d['allocation_by_consumer'],'unfilled_workers':d['unfilled_workers']},
                'runtime_observed':r['observed'],'automatic_replenishment':bool(r['observed'] and d['needs_replenishment'] and not any(x.get('productive',True) for x in r['running'])),'agents_launched':0}
