"""Exact bounded mate search, exporting rational left-kernel certificates."""
from poisson import q,r,w,bracket
import sympy as s
import json, sys
from pathlib import Path

def run(n):
    support=[q**i*r**j*w**k for k in range(2) for j in range(4) for i in range(5)]
    Fs=[q,r,q+r+w,q+r*w,q+r+q*r*w,q+w+q**2*r+r**2*w,
        q**2+q*r+w*r**2+q*r*w,q+r+(2*w-1)*q**2+q**(n+4),
        q+r+w+q**2*r**2*w+q**(n+1)*r**2]
    result=[]
    for f in Fs:
        ps=[s.Poly(bracket(f,g,n),q,r,w) for g in support]
        rows=sorted({(0,0,0)}.union(*(set(p.monoms()) for p in ps)))
        M=s.Matrix([[p.coeff_monomial(row) for p in ps] for row in rows])
        rhs=s.Matrix([int(row==(0,0,0)) for row in rows])
        H=M.T.col_join(rhs.T); z=s.zeros(M.cols+1,1);z[-1]=1
        try:dual,params=H.gauss_jordan_solve(z)
        except ValueError:
            sol,params=M.gauss_jordan_solve(rhs)
            g=s.expand(sum(a*b for a,b in zip(sol.xreplace(dict.fromkeys(params,s.S.Zero)),support)))
            assert bracket(f,g,n)==1
            item={'n':n,'F':str(f),'status':'CANDIDATE','G':str(g)}
        else:
            dual=dual.xreplace(dict.fromkeys(params,s.S.Zero))
            assert dual.T*M==s.zeros(1,M.cols)
            assert (dual.T*rhs)[0]==1
            sparse=[{'row':list(rows[i]),'coefficient':str(v)} for i,v in enumerate(dual) if v]
            item={'n':n,'F':str(f),'status':'BOUNDED-NONMEMBERSHIP','q_cap':4,'r_cap':3,'w_cap':1,'columns':len(support),'rows':len(rows),'dual':sparse}
        result.append(item)
        print(n,str(f),item['status'],'dual_terms',len(item.get('dual',[])),flush=True)
    out=Path(__file__).resolve().parents[1]/'results'/f'fixed-n{n}.json';out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+'\n')
    return result
if __name__=='__main__':
    for n in map(int,sys.argv[1:] or [2,4,6]):run(n)
