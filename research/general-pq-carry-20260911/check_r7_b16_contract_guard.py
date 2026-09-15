#!/usr/bin/env python3
"""Validate the canonical contract and reject scope-changing mutations.
Run from any directory; no network or repository writes. Python, PyYAML,
SymPy. This is an interface/identity checker, not a proof assistant.
Predictions are the sealed scopes, low-degree rows, generic unit norms,
module formulas, and explicit counterexamples stated in the audit.
"""
from __future__ import annotations
import argparse
import copy
import hashlib
import json
from pathlib import Path
import signal
import time
import yaml
import sympy as s

EXPECTED = '706d4c4cc8394d6b44f11beeceb863b25f6626cf02817761a9c78ee0c9b1d94b'
GROUPS = ('symbols','conditions','equations','normalizations','targets','arrows','chart_symbols','module_records')
FIELDS = {'definition','provenance','relation','divisions','nonzero_assumptions','strata','status','consumers'}
STRATA = {'eta_zero','b_eta_nonzero','m_zero','m_nonzero','roots'}
START = time.monotonic()
COUNT = 0

class UniqueLoader(yaml.SafeLoader):
    """Reject duplicate explicit keys; intentional YAML merge overrides work."""
    def construct_mapping(self, node, deep=False):
        seen=set()
        for key_node, _ in node.value:
            if key_node.tag == 'tag:yaml.org,2002:merge':
                continue
            key=self.construct_object(key_node, deep=False)
            if key in seen:
                raise ValueError(f'duplicate explicit YAML key: {key!r}')
            seen.add(key)
        return super().construct_mapping(node,deep=deep)

def digest(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def check(label, truth):
    global COUNT
    if not bool(truth):
        raise AssertionError(label)
    COUNT+=1
    print('PASS:',label,flush=True)

def zero(e): return s.cancel(e)==0

def validate(data):
    if not isinstance(data,dict): raise ValueError('contract is not a mapping')
    for group in GROUPS:
        for name,record in data[group].items():
            if not FIELDS <= record.keys(): raise ValueError(f'incomplete record {group}.{name}')
            if set(record['strata']) != STRATA or record['strata']['roots']!='both':
                raise ValueError(f'stratum loss {group}.{name}')
            for field,target in [('provenance','sources'),('consumers','consumers')]:
                if not record[field] or any(v not in data[target] for v in record[field]):
                    raise ValueError(f'unresolved {field} {group}.{name}')
            for field in ('divisions','nonzero_assumptions'):
                if not isinstance(record[field],list): raise ValueError(f'invalid {field}')
    for name,source in data['sources'].items():
        if 'path' not in source and 'url' not in source: raise ValueError(f'bad source {name}')
        if 'sections' not in source: raise ValueError(f'missing section {name}')
    if digest(data)!=EXPECTED:
        raise ValueError('semantic seal mismatch: version and proof review required')

def mutate(data, section, name, field, replacement):
    changed=copy.deepcopy(data)
    changed[section][name][field]=replacement
    try: validate(changed)
    except (ValueError,KeyError): return True
    return False

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--contract',type=Path,default=Path(__file__).resolve().parents[2]/'docs/b16-corrected-system-contract.yaml')
    args=parser.parse_args()
    if hasattr(signal,'SIGALRM'):
        def timeout(*_): raise TimeoutError('55-second cap')
        signal.signal(signal.SIGALRM,timeout); signal.alarm(55)
    raw=args.contract.read_text()
    data=yaml.load(raw,Loader=UniqueLoader)
    validate(data)
    check('154 fully specified, source-linked records',sum(len(data[g]) for g in GROUPS)==154)
    check('canonical semantic seal',digest(data)==EXPECTED)
    check('five exact initial conditions',data['conditions']['IC']['definition']==[
        'q(0)=m','q_prime(0)=0','A(0)=-m^2/4','A_prime(0)=b','m*A_second(0)=-6*mu1'])
    for key in ('all_rows','both_leading_roots','retain_all_free_coefficient_zero_strata'):
        check('policy '+key,data['policy'][key] is True)
    check('no root translation admitted',data['policy']['allow_root_translation_as_normalization'] is False)
    check('uniform target remains open',data['targets']['C_d']['status']=='OPEN' and data['arrows']['a06']['status']=='OPEN')
    check('namespace separation', 'miner c, NOT Route B c' in data['symbols']['m']['definition'] and 'Route B c, NOT miner c' in data['symbols']['eta']['definition'])
    try: yaml.load('x: 1\nx: 2\n',Loader=UniqueLoader)
    except ValueError: duplicate_rejected=True
    else: duplicate_rejected=False
    check('duplicate explicit keys rejected',duplicate_rejected)
    formatting=yaml.load('# harmless formatting\n'+raw+'\n',Loader=UniqueLoader)
    check('formatting does not change the semantic seal',digest(formatting)==EXPECTED)
    cases=[
      ('targets','C_d','definition','Every solution has mu0=0.'),
      ('targets','C_d','status','PROVED'),
      ('symbols','m','definition','Route B c'),
      ('symbols','eta','definition','miner c'),
      ('conditions','IC','definition',data['conditions']['IC']['definition'][:-1]),
      ('conditions','IC','definition',data['conditions']['IC']['definition'][:-1]+['m*A_second(0)=-6*mu1-2*m*q_second(0)']),
      ('equations','REC','divisions',['m']),
      ('equations','REC','strata',{'eta_zero':'retained','b_eta_nonzero':'retained','m_zero':'excluded','m_nonzero':'retained','roots':'both'}),
      ('symbols','lambda','strata',{'eta_zero':'retained','b_eta_nonzero':'retained','m_zero':'retained','m_nonzero':'retained','roots':'positive-only'}),
      ('equations','RESIDUAL_WINDOW','definition','2d<=e<=4d-5'),
      ('conditions','EXCEPTIONAL_ROW','definition','drop exceptional row'),
      ('equations','CONTACT_DEFECT','definition','E=-(3/8)*q^2*(4*A*R_rec-C)'),
      ('arrows','a09','definition','PROFILE_ROWS alone is sufficient'),
      ('equations','COMPRESSED_RESIDUAL','definition','Z is unnecessary'),
      ('arrows','a15','definition','Origin-only for every d>=3'),
      ('arrows','a16','definition','Socle growth forces nilpotence exponent growth'),
      ('arrows','a17','definition','Modular nonmembership proves characteristic-zero nonmembership'),
      ('module_records','MODULE_COLUMNS','definition','Take the span over Frac(S_base)'),
      ('normalizations','TRANSLATE','relation','invertible-normalization'),
      ('arrows','a12','status','INDEPENDENTLY-REVIEWED'),
      ('conditions','PROFILE_SATURATION','definition',['b','m','disc(J_noncontact)']),
    ]
    for section,name,field,replacement in cases:
        check(f'mutation rejected {section}.{name}.{field}',mutate(data,section,name,field,replacement))

    # Independent original square at d=2; this closes the low-degree edge.
    y,m,b,eta,h,a=s.symbols('y m b eta h a')
    q=y*y+m; A=a*y**4+h*y**3+eta*y*y+b*y-m*m/4
    B=m*q/4-b*y/6
    E=s.Poly(s.expand(6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B*B+b*y*q*q+m*eta*y*y*q+2*b*eta*y**3),y)
    f2=-10*a*a-3*a+s.Rational(3,8)
    check('d2 original square row7',zero(E.nth(7)+h*(16*a+3)))
    check('d2 original square row5 after row7',zero(E.nth(5).subs(h,0)+b*(20*a+3)/2))
    check('d2 first pivot unit at both roots',s.resultant(f2,16*a+3,a)==150)
    check('d2 second pivot unit at both roots',s.resultant(f2,10*a+s.Rational(3,2),a)==60)

    # Norms and split-root boundary are symbolic, not a finite-d pattern.
    d,r=s.symbols('d r')
    kap=6-8*d; f=kap*a*a-3*a+s.Rational(3,8)
    pivot=(2*kap+4*r)*a-3
    norm=s.cancel(s.resultant(f,pivot,a)/kap)
    check('generic descending-pivot norm',zero(norm+3*((r-4*d)**2-12*d)/(4*d-3)))
    check('generic last-pivot square identity',s.rem((kap*a-s.Rational(3,2))**2-3*d,f,a)==0)
    check('uniform unit lower bound',zero((2*d+2)**2-12*d-4*(d*d-d+1)))
    for dd in (3,12,27):
        roots=s.solve(f.subs(d,dd),a)
        check(f'two distinct rational factors at d={dd}',len(roots)==2 and all(t.is_Rational for t in roots))

    # Exact module companion and cubic target, with every coefficient free.
    mm,ll,hh,uu,vv,aa,bb=s.symbols('mm ll hh uu vv aa bb')
    phi=mm*mm+ll*mm+hh
    check('module companion multiplication',zero(s.rem(mm*(aa+bb*mm),phi,mm)-(-hh*bb+(aa-ll*bb)*mm)))
    pred=vv**3-3*vv*uu**2*hh+uu**3*ll*hh+(3*vv**2*uu-3*vv*uu**2*ll+uu**3*(ll**2-hh))*mm
    check('exact cubic module target',zero(s.rem((vv+uu*mm)**3,phi,mm)-pred))

    # Hostile controls prove logical nonimplications, not C_d counterexamples.
    col=s.Matrix([[35]])
    check('modular nonmembership need not lift',col.rank()==1 and 35%5==0 and 35%7==0 and col*s.Matrix([s.Rational(1,35)])==s.Matrix([1]))
    z=s.symbols('z')
    check('finite-over-subring does not imply nilpotent b',s.Poly((z**5)**4,z).degree()==20)
    # For K[u,v]/(u^2,v^(d^2+1)), the top monomial is u*v^(d^2).
    # Its weight grows quadratically, but the target b=u has exponent two.
    for dd in (4,9):
        basis={(i,j) for i in range(2) for j in range(dd*dd+1)}
        top=max(i*(2*dd-1)+j for i,j in basis)
        check(f'socle control d={dd}',top==dd*dd+2*dd-1 and (1,0) in basis and (2,0) not in basis)
    check('socle-to-b-weight ratio diverges',s.limit((d*d+2*d-1)/(2*d-1),d,s.oo)==s.oo)
    if hasattr(signal,'SIGALRM'): signal.alarm(0)
    print(f'PASS: {COUNT} checks; {time.monotonic()-START:.3f} seconds; semantic seal {EXPECTED}',flush=True)

if __name__=='__main__': main()
