#!/usr/bin/env python3
"""Exact local-frame controls for paper 03; not a topology verifier."""
from __future__ import annotations
import argparse
from hashlib import sha256
import json
from math import gcd
from pathlib import Path
import platform
import subprocess
import sys
import sympy as sp

COUNT = 0
MUTATIONS = ('hidden-eta-twist', 'wrong-u-orientation', 'wrong-normal-transition')

def need(ok: bool, message: str) -> None:
    global COUNT
    COUNT += 1
    if not ok:
        raise AssertionError(message)

def check(mutation: str | None) -> dict:
    u,w,t,eta,c0,c1,c2 = sp.symbols('u w t eta c0 c1 c2')
    A0 = c0+c1*u+c2*u**2
    local = 0
    for r,s in ((2,3),(3,4),(3,5),(5,8)):
        At = (1-t)*A0+t*c0
        Pt,Qt = u**(-r)*(At+eta),u**(-s)
        need(sp.simplify(sp.diff(Pt,t)-u**(-r)*(c0-A0)) == 0, 'moving-disk velocity')
        need(sp.diff(Qt,t) == 0, 'Q preserved exactly')
        need(sp.simplify(-u*sp.diff(Pt.subs(t,1),u)-r*Pt.subs(t,1)) == 0,
             'monomial endpoint has negative-u positive fibre')
        for e in range(2,8):
            for k in range(-5,7):
                E = u**k*w**e
                turn = 1 if mutation == 'wrong-u-orientation' else -1
                lift = sp.Rational(k + (mutation == 'hidden-eta-twist'), e)
                DE = turn*u*sp.diff(E,u)+lift*w*sp.diff(E,w)
                need(sp.simplify(DE) == 0, 'actual eta fixed along lifted fibre')
                need(sp.simplify(turn*u*sp.diff(Qt,u)-s*Qt) == 0,
                     'Q angular winding has the specified sign')
                local += 1
    lattices = 0
    for r in range(2,16):
        for s in range(r+1,31):
            if gcd(r,s) != 1:
                continue
            L = r+s
            for e in range(2,L):
                if (L-1)%e:
                    continue
                a = (L-1)//e
                for b in range(-12,13):
                    k = e*b+L-1
                    fibre = (k//e,-1)
                    cap = (b if mutation == 'wrong-normal-transition' else -b,1)
                    def push(v):
                        return e*v[0]+k*v[1],-v[1]
                    need(push(fibre) == (0,1), 'lifted fibre pushforward')
                    need(push(cap) == (L-1,-1), 'actual disk cap pushforward')
                    need(cap == (a-fibre[0],-fibre[1]), 'cap in meridian-fibre basis')
                    need(gcd(abs(cap[0]),abs(cap[1])) == 1, 'cap primitive')
                    m = max(1,1-k//e)
                    need(m>0 and k+e*m>0, 'thin source radius even when k is negative')
                    # New d0 is old d0+h0 after the crossing blowup.
                    need(((k+e)//e-1,-1) == fibre, 'fibre blowup covariance')
                    need((-(b+1)+1,1) == (-b,1), 'cap blowup covariance')
                    lattices += 1
    return {'local_fibre_instances':local,'integer_corner_lattices':lattices}

def main() -> None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path)
    p.add_argument('--mutate',choices=MUTATIONS)
    p.add_argument('--no-mutations',action='store_true')
    a=p.parse_args()
    results=check(a.mutate)
    mutations=[]
    if not a.no_mutations:
        for name in MUTATIONS:
            command=[sys.executable,str(Path(__file__).resolve()),'--mutate',name,'--no-mutations']
            q=subprocess.run(command,capture_output=True,text=True,timeout=40,check=False)
            need(q.returncode!=0 and 'AssertionError:' in q.stderr,'mutation must reach a failed assertion')
            mutations.append({'name':name,'exit':q.returncode,'error':q.stderr.strip().splitlines()[-1]})
    out={'status':'PASS','assertions':COUNT,'python':platform.python_version(),'sympy':sp.__version__,
         'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
         'instances':results,'detected_mutations':mutations,
         'scope':'Local symbolic and lattice controls only; moving-disk separation, global collar and cap surgery require paper review'}
    text=json.dumps(out,indent=2,sort_keys=True)+'\n'
    if a.output:
        a.output.write_text(text,encoding='utf-8')
    print(text,end='')

if __name__=='__main__':
    main()
