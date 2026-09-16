"""Replay saved duals without trusting the generating linear solver."""
from pathlib import Path
import json
import sympy as s
from poisson import q,r,w,bracket
ROOT=Path(__file__).resolve().parents[1]

def run():
    packet=json.loads((ROOT/'results'/'fixed-certificates.json').read_text())
    count=0
    for record in packet['certificates']:
        n=record['n'];f=s.sympify(record['F'],locals={'q':q,'r':r,'w':w})
        dual={tuple(e[:3]):s.Rational(e[3]) for e in record['dual']}
        assert dual.get((0,0,0),0)==1;count+=1
        for k in range(2):
            for j in range(4):
                for i in range(5):
                    p=s.Poly(bracket(f,q**i*r**j*w**k,n),q,r,w)
                    assert sum(c*p.coeff_monomial(m) for m,c in dual.items())==0
                    count+=1
    result={'certificates':len(packet['certificates']),'exact_assertions':count,
            'columns_replayed':40*len(packet['certificates']),'status':'PASS; bounded scopes only'}
    (ROOT/'results'/'replay.json').write_text(json.dumps(result,indent=2)+'\n')
    return result
if __name__=='__main__':print(json.dumps(run(),indent=2))
