"""Global marginal-gain scheduler. It proposes work; it never launches agents."""
from __future__ import annotations
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import yaml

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
        if self.policy.get('mode') != 'marginal-gain' or self.policy.get('objective') != 'maximize_jc2_marginal_gain':
            raise ValueError('PLAN must use marginal-gain / maximize_jc2_marginal_gain')
        if {'primary', 'lane_order'} & set(self.policy):
            raise ValueError('Manual primary/lane_order scheduling is forbidden')
        self.bank = load_yaml(self.repo / self.policy['bank'])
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
        self._base_sets = None

    def gates(self, job):
        p = job['_package']; out = list(p.get('requires', [])) + list(job.get('requires', []))
        if p.get('role') == 'application': out += list(self.state.get(p['consumer']).get('start_requires', []))
        return list(dict.fromkeys(out))

    def readiness(self, job):
        why = []
        if job['_lane'].get('state', 'available') in {'closed', 'parked'}: why.append('lane:' + job['_lane']['state'])
        if job['state'] not in OPEN: why.append('job:' + job['state'])
        why += ['gate:' + g for g in self.gates(job) if not self.state.accepted(g)]
        why += ['after:' + k for k in job.get('after', []) if k not in self.jobs or self.jobs[k]['state'] != 'done']
        why += ['covered:' + k for k in job.get('covered_by', []) if self.state.accepted(k)]
        return {'id': job['id'], 'lane': job['lane'], 'package': job['package'], 'runnable': not why,
                'blocked_by': why, 'state': job['state'], 'output': job['output']}

    def ready(self): return [self.readiness(self.jobs[k]) for k in sorted(self.jobs)]

    def capsule(self, key):
        if key not in self.jobs: raise ValueError('Unknown job: ' + key)
        j = self.jobs[key]; p, lane = j['_package'], j['_lane']
        refs = list(dict.fromkeys(lane['parents'] + p.get('inputs', []) + [p['consumer']]))
        ctx = [self.state.compact(r) for r in refs]
        files = sorted(set(f for n in ctx for f in n.get('files', []) + ([n['file']] if n.get('file') else [])))
        return {'job': {k:v for k,v in j.items() if not k.startswith('_')}, 'lane_scope': lane['scope'],
                'baseline': lane['baseline'], 'package': {k:v for k,v in p.items() if k != 'jobs'},
                'readiness': self.readiness(j), 'current_graph_context': ctx, 'evidence_files': files,
                'instruction': 'Work only this capsule; keep one unchanged source; return a proved, narrowed, no-go or blocked result; do not promote parents.'}

    def _routes(self, goal): return self.state.goal_routes(goal)

    def _options(self, expr, solved=frozenset(), trail=()):
        if isinstance(expr, str):
            if expr in trail: raise ValueError('Logical cycle')
            if expr in solved or self.state.accepted(expr): return [frozenset()]
            n = self.state.get(expr)
            if n.get('status') == 'REFUTED' or n.get('lifecycle') == 'retired': return []
            if 'requires' in n:
                if self._routes(expr): raise ValueError('Goal has requires and routes: ' + expr)
                return self._options(n['requires'], solved, (*trail, expr))
            routes = self._routes(expr)
            return self._options({'any':[r['requires'] for _,r in routes]}, solved, (*trail, expr)) if routes else [frozenset([expr])]
        if not isinstance(expr, dict) or len(expr) != 1: raise ValueError('Bad logic')
        if 'unknown' in expr: return [frozenset(['UNKNOWN:' + str(expr['unknown'])])]
        op, children = next(iter(expr.items()))
        if op not in {'all','any'} or not children: raise ValueError('Bad all/any')
        pieces = [self._options(c, solved, trail) for c in children]
        if op == 'any': raw = [x for p in pieces for x in p]
        else:
            raw = [frozenset()]
            for p in pieces:
                if len(raw)*len(p) > 4096: raise ValueError('Obligation expansion too large')
                raw = [a|b for a in raw for b in p]
        uniq = sorted(set(raw), key=lambda s:(len(s),sorted(s)))
        return [s for s in uniq if not any(t < s for t in uniq)]

    @staticmethod
    def _cost(s): return sum(1.5 if x.startswith('UNKNOWN:') else 1.0 for x in s)

    def _terminal_sets(self, solved=frozenset()): return self._options('JC2_RESOLUTION', solved)

    def _leverage(self, consumer):
        before = self._base_sets if self._base_sets is not None else self._terminal_sets()
        self._base_sets = before
        after = self._terminal_sets(frozenset([consumer]))
        if not before: return 0.0
        before_best = min(map(self._cost,before))
        best = max(0.0, before_best - min(map(self._cost,after), default=before_best))
        part = sum(1/(1+self._cost(s)) for s in before if consumer in s)
        collapse = max(0, len(before)-len(after))/max(1,len(before))
        return best + .5*part + .5*collapse

    def _unlock(self, consumer):
        n = 0
        for j in self.jobs.values():
            if j['state'] not in OPEN or consumer not in self.gates(j): continue
            if [x for x in self.readiness(j)['blocked_by'] if x != 'gate:' + consumer] == []: n += 1
        return n

    def _base_score(self, j):
        consumer = j['_package']['consumer']; impact = self.state.impact(consumer)
        siblings = [x for x in self.jobs.values() if x['lane']==j['lane'] and x['package']==j['package'] and x['id']!=j['id']]
        h = Counter(x['state'] for x in siblings)
        history = 1/(1 + .55*h['retired'] + .08*h['done'] + .04*h['narrowed'])
        mapped = int(bool(impact.get('shortest_relevance_paths'))); fanout = len(impact.get('direct_consumers', []))
        review = int(bool(j.get('candidate') or j.get('review_policy')))
        return (1 + 4*self._leverage(consumer) + .45*self._unlock(consumer) + .15*fanout + .35*mapped + 1.25*review) * history

    @staticmethod
    def _diversity(j, counts):
        return 1/(1 + .85*counts['package'][(j['lane'],j['package'])]
                  + .35*counts['consumer'][j['_package']['consumer']] + .06*counts['lane'][j['lane']])

    def _select(self, available, slots, running):
        pool = {r['id']:r for r in available}; base = {k:self._base_score(self.jobs[k]) for k in pool}
        counts = {'package':Counter(), 'consumer':Counter(), 'lane':Counter()}
        for r in running:
            j = self.jobs.get(r.get('job'))
            if j:
                counts['package'][(j['lane'],j['package'])]+=1; counts['consumer'][j['_package']['consumer']]+=1; counts['lane'][j['lane']]+=1
        out=[]
        while pool and len(out)<slots:
            scored=[]
            for k,r in pool.items():
                d=self._diversity(self.jobs[k],counts); scored.append((base[k]*d,base[k],k,r,d))
            mg,b,k,r,d=max(scored,key=lambda x:(x[0],x[1],x[2])); j=self.jobs[k]
            out.append({**r,'marginal_gain':round(mg,6),'base_score':round(b,6),'diversity_multiplier':round(d,6)})
            counts['package'][(j['lane'],j['package'])]+=1; counts['consumer'][j['_package']['consumer']]+=1; counts['lane'][j['lane']]+=1
            del pool[k]
        return out

    def validate(self):
        errors=[]; tasks={}; outputs=set()
        if self.policy.get('model')!='Luna' or self.policy.get('leads')!=7 or self.policy.get('children_per_lead')!=7: errors.append('Execution must be Luna 7x7')
        if {'primary','lane_order'} & set(self.policy): errors.append('Manual scheduling field in PLAN')
        for lid,lane in self.lanes.items():
            if lane.get('state','available') not in {'available','closed','parked'}: errors.append(lid+': invalid lane state')
            for f in ('scope','baseline','parents','boundary'):
                if not lane.get(f): errors.append(lid+': missing '+f)
            for p in lane.get('packages',[]):
                if FORBIDDEN & set(p): errors.append(lid+'/'+p['id']+': manual priority field')
                for f in ('target','consumer','falsifier','jobs'):
                    if not p.get(f): errors.append(lid+'/'+p['id']+': missing '+f)
                for ref in lane['parents']+p.get('inputs',[])+[p['consumer'],lane['goal']]:
                    try:self.state.get(ref)
                    except ValueError as e:errors.append(str(e))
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
        return {'errors':errors,'lanes':len(self.lanes),'packages':sum(len(x.get('packages',[])) for x in self.lanes.values()),'jobs':len(self.jobs),'proof_certificate':False}

    def runtime(self, path=None):
        if path is None:return {'observed':False,'running':[],'caps':{}}
        r=json.loads(Path(path).read_text()); t=datetime.fromisoformat(r['observed_at'].replace('Z','+00:00'))
        if t.tzinfo is None or not -30 <= (datetime.now(timezone.utc)-t).total_seconds() <= 300: raise ValueError('Stale runtime')
        if len({x['job'] for x in r['running']}) != len(r['running']): raise ValueError('Duplicate runtime job')
        if len({x['agent'] for x in r['running']}) != len(r['running']): raise ValueError('Duplicate runtime agent')
        r['observed']=True; return r

    def dispatch(self, runtime=None):
        r=runtime or self.runtime(); caps=r.get('caps',{}); leads=min(7,caps.get('leads',7)); each=min(7,caps.get('children_per_lead',7)); total=min(leads*each,caps.get('children_total',leads*each))
        running=r['running']; busy={x['job'] for x in running}; selected=self._select([x for x in self.ready() if x['runnable'] and x['id'] not in busy],max(0,total-len(running)),running)
        occupied=Counter(x['lead'] for x in running); lead_ids=list(dict.fromkeys(x['lead'] for x in running)); n=1
        while len(lead_ids)<leads:
            name='luna-lead-'+str(n); n+=1
            if name not in lead_ids:lead_ids.append(name)
        cap={x:max(0,each-occupied[x]) for x in lead_ids[:leads]}; home=defaultdict(Counter)
        for x in running:
            j=self.jobs.get(x['job'])
            if j:home[x['lead']][(j['lane'],j['package'])]+=1
        proposed=[]
        for row in selected:
            candidates=[x for x in lead_ids[:leads] if cap[x]>0]
            if not candidates:break
            pk=(row['lane'],row['package']); lead=max(candidates,key=lambda x:(home[x][pk],cap[x],-occupied[x])); cap[lead]-=1;occupied[lead]+=1;home[lead][pk]+=1
            proposed.append({'lead':lead,'job':row['id'],'lane':row['lane'],'package':row['package'],'model':'Luna','output':row['output'],'marginal_gain':row['marginal_gain'],'base_score':row['base_score'],'diversity_multiplier':row['diversity_multiplier']})
        return {'objective':'maximize_jc2_marginal_gain','target_children':49,'runtime_observed':r['observed'],'observed_running':len(running) if r['observed'] else None,'effective_child_ceiling':total,'proposed':proposed,'proposed_count':len(proposed),'allocation_by_lane':dict(Counter(x['lane'] for x in proposed)),'allocation_by_package':dict(Counter(x['lane']+'/'+x['package'] for x in proposed)),'unfilled_slots':max(0,total-len(running)-len(proposed)),'agents_launched':0}

    def health(self, runtime=None):
        r=runtime or self.runtime(); rows=self.ready(); lanes=[]
        for lid in sorted(self.lanes):
            xs=[x for x in rows if x['lane']==lid]; ids=[x['id'] for x in xs if x['runnable']]; best=max((self._base_score(self.jobs[k]) for k in ids),default=None)
            lanes.append({'lane':lid,'state':self.lanes[lid].get('state','available'),'ready':len(ids),'not_ready':len(xs)-len(ids),'best_base_score':None if best is None else round(best,6)})
        lanes.sort(key=lambda x:(x['best_base_score'] is not None,x['best_base_score'] or -1,x['lane']),reverse=True)
        checks=self.validate(); d=self.dispatch(r) if not checks['errors'] else None; productive=any(x.get('productive',True) for x in r['running'])
        return {'objective':'maximize_jc2_marginal_gain','lanes':lanes,'total_jobs':len(self.jobs),'validation_errors':checks['errors'],'runtime_observed':r['observed'],'automatic_replenishment':bool(r['observed'] and d and d['unfilled_slots'] and not productive),'dispatch_summary':None if not d else {'proposed_count':d['proposed_count'],'allocation_by_lane':d['allocation_by_lane'],'unfilled_slots':d['unfilled_slots']},'agents_launched':0}
