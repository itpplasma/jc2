#!/usr/bin/env python3
"""Headless replay with a 16 GiB aggregate RSS watchdog and CPU/wall limits."""
from pathlib import Path
import json, os, resource, signal, subprocess, sys, time
ROOT=Path(__file__).resolve().parent
LIMIT=16*1024**3
RUNTIME=ROOT/'runtime'
PYTHON='/Users/ert/proj/jc2/.venv/bin/python'

def limits():
    resource.setrlimit(resource.RLIMIT_CPU,(3600,3600))

def main():
    name=sys.argv[1] if len(sys.argv)>1 else 'replay'
    command=sys.argv[2:] or ['/bin/bash','verify_all.sh']
    env=os.environ.copy()
    env.update(PYTHON=PYTHON, PYTHONPATH=str(RUNTIME/'deps'), PYTHONDONTWRITEBYTECODE='1',
               MPLBACKEND='Agg', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', FLINT_NUM_THREADS='1')
    env.pop('DISPLAY',None)
    prior=sum(json.loads(f.read_text())['wall_seconds'] for f in ROOT.glob('*-outcome.json'))
    budget=min(float(env.get('REPLAY_STEP_SECONDS','3600')),max(0,3600-prior))
    if budget<=0: raise RuntimeError('total replay budget exhausted')
    started=time.monotonic(); peak=0; reason=None
    log=ROOT/(name+'.log')
    with log.open('w') as out:
        p=subprocess.Popen(command,cwd=RUNTIME/'exact_replay',env=env,stdout=out,stderr=subprocess.STDOUT,
                           start_new_session=True,preexec_fn=limits)
        while p.poll() is None:
            snapshot=subprocess.check_output(['/bin/ps','-axo','pid=,pgid=,rss='],text=True)
            rows=[tuple(map(int,line.split())) for line in snapshot.splitlines() if line.strip()]
            rss=sum(row[2]*1024 for row in rows if row[1]==p.pid)
            peak=max(peak,rss)
            if rss>int(0.9*LIMIT): reason='MEMORY_WATCHDOG_90_PERCENT_LIMIT'
            if time.monotonic()-started>budget: reason='WALL_TIME_EXCEEDED'
            if reason:
                os.killpg(p.pid,signal.SIGKILL);break
            time.sleep(0.1)
        code=p.wait()
    report=dict(command=command,python=PYTHON,wall_seconds=round(time.monotonic()-started,3),
                exit_code=code,wall_budget_seconds=budget,limit_bytes=LIMIT,peak_aggregate_rss_bytes=peak,
                stop_reason=reason,log=log.name,rlimits=['CPU'], memory_enforcement='aggregate process-group RSS watchdog at 90% of 16 GiB; macOS rejects AS/DATA/RSS setrlimit', sampling_seconds=0.1)
    (ROOT/(name+'-outcome.json')).write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    return code or (1 if reason else 0)
if __name__=='__main__': sys.exit(main())
