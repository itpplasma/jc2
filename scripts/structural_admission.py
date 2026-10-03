"""Structural admission for new B0 work; declarations are not proof certificates."""
from __future__ import annotations
FIELDS = {'kind', 'claim', 'quantifiers', 'gain', 'failure'}
KINDS = {'theorem', 'review', 'falsifier'}

def problems(queue, job, key=None):
    """Return per-job admission failures for both readiness and validation."""
    if (job.get('lane') != 'B0' or queue.consumer(job) != 'B0_NEW_GLOBAL_INPUT'
            or job.get('state', 'open') not in {'open', 'narrowed'}):
        return []
    key = key or job.get('id', '<unidentified B0 job>')
    contract = job.get('structural_contract')
    if not isinstance(contract, dict) or set(contract) != FIELDS:
        return [key + ': B0 work needs an exact structural_contract']
    errors=[]
    kind=contract['kind']
    if not isinstance(kind,str) or kind not in KINDS:
        errors.append(key + ': invalid structural kind')
    for name in FIELDS - {'kind'}:
        if not isinstance(contract[name], str) or not contract[name].strip():
            errors.append(key + ': empty structural ' + name)
    if kind == 'review' and not job.get('candidate'):
        errors.append(key + ': review needs an exact candidate path')
    if kind == 'falsifier':
        target_id=job.get('tests_claim')
        target=queue.jobs.get(target_id) if isinstance(target_id,str) else None
        if (not target or target.get('structural_contract', {}).get('kind') != 'theorem'
                or queue.consumer(target) != queue.consumer(job)):
            errors.append(key + ': finite probe must test a theorem in the same consumer')
    for dep in job.get('after', []):
        parent = queue.jobs.get(dep, {})
        if (kind == 'falsifier' and
                parent.get('structural_contract', {}).get('kind') == 'falsifier'):
            errors.append(key + ': a finite probe may not spawn another finite probe')
    return errors

def validate_b0(queue):
    return [error for key,job in queue.jobs.items() for error in problems(queue,job,key)]
