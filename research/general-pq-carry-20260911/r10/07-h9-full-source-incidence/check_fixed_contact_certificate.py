"""Construct and verify the exact full-source certificate of note 004.

Run: python check_fixed_contact_certificate.py --output certificate.json
No Groebner basis, numerical roots, input pickle, network, or guessed pivots.
All source coefficients and both beta embeddings are retained. This proves
ONLY the explicitly stated fixed-contact sector, not universal H9.
The five polynomial row inputs are also independently checked against the
FULL native Poisson bracket. Predictions/scopes: notes 001--004.
"""
from check_source_prefix import PP, PZERO, build, native_bracket
from source_row_field import columns, C as CONTACT_SOURCE
from math import comb
from pathlib import Path
import argparse, hashlib
from source_row_field import K,ZERO,ONE,add,mul,scale
import json

A='a2_4';B='a5_4';C='a6_4';X='X';T='T'

def power(p,n):
    out=PP.co(1)
    while n:
        if n&1:out=out*p
        p=p*p;n//=2
    return out

def varpow(name,n):return PP({((name,n),) if n else ():ONE})

def substitute(p,values):
    out=PZERO
    for mon,c in p.d.items():
        coeff=c;kept=[]
        for v,n in mon:
            if v in values:coeff=coeff*values[v]**n
            else:kept.append((v,n))
        out=out+PP({tuple(kept):coeff})
    return out

def univar(p,name):
    out={}
    for mon,c in p.d.items():
        assert all(v==name for v,n in mon)
        n=dict(mon).get(name,0);out[n]=out.get(n,ZERO)+c
    return {n:c for n,c in out.items() if c}

def embed(p,name=T):return PP({((name,n),) if n else ():c for n,c in p.items()})

def divrem(f,g):
    if not g:raise ZeroDivisionError
    q={};r=f.copy();dg=max(g);lc=g[dg]
    while r and max(r)>=dg:
        j=max(r)-dg;c=r[max(r)]/lc;q[j]=q.get(j,ZERO)+c
        r=add(r,scale({i+j:v for i,v in g.items()},-c))
    return q,r

def bezout(f,g):
    old,r=f.copy(),g.copy();u,v={0:ONE},{};s,t={},{0:ONE}
    while r:
        q,rem=divrem(old,r)
        old,r=r,rem;u,v=v,add(u,scale(mul(q,v),-1));s,t=t,add(s,scale(mul(q,t),-1))
    assert set(old)=={0},('nonunit gcd',old)
    inv=ONE/old[0];u=scale(u,inv);s=scale(s,inv)
    assert add(mul(u,f),mul(s,g))=={0:ONE}
    return u,s

def quotient_linear(p,name,root):
    groups={}
    for mon,c in p.d.items():
        d=dict(mon);j=d.pop(name,0)
        groups[j]=groups.get(j,PZERO)+PP({tuple(sorted(d.items())):c})
    n=max(groups,default=0);carry=PZERO;out=PZERO
    for j in range(n,0,-1):
        carry=groups.get(j,PZERO)+carry*root
        out=out+carry*varpow(name,j-1)
    rem=groups.get(0,PZERO)+carry*root
    assert not rem,('nonzero synthetic remainder',name,len(rem.d))
    assert not (out*(PP.var(name)-root)-p)
    return out

def source_reduced(p):
    p=substitute(p,{B:K(4)/3});out=PZERO;residues=set()
    for mon,co in p.d.items():
        d=dict(mon);aa=d.get(A,0);cc=d.get(C,0)
        assert not(set(d)-{A,C})
        residues.add((aa+3*cc)%5)
    assert len(residues)==1
    residue=residues.pop()
    for mon,co in p.d.items():
        d=dict(mon);aa=d.get(A,0);cc=d.get(C,0)
        xx=(aa+3*cc-residue)//5
        out=out+co_poly(co,xx,cc)
    return residue,out

def co_poly(co,xx,tt):
    mon=tuple((v,n) for v,n in [(T,tt),(X,xx)] if n)
    return PP({mon:co})

def xcoeff(p,degree):
    out={}
    for mon,c in p.d.items():
        d=dict(mon)
        if d.get(X,0)==degree:
            j=d.get(T,0);out[j]=out.get(j,ZERO)+c
    return {j:c for j,c in out.items() if c}

def certificate(result):
    e={r:result[5][r][0] for r in [14,18,22,25,30]}
    print('Certificate inputs: five exact compatibility polynomials',flush=True)
    b0=K(4)/3
    u14=e[14].d[((A,2),(B,1))]
    assert not(e[14]-varpow(A,2)*(PP.var(B)-b0)*u14)
    print('r14 split checked',flush=True)
    # The a=0 fibre: exact c^3, then two coprime univariate b polynomials.
    zero18=substitute(e[18],{A:ZERO});lam=zero18.d[((C,3),)]
    assert zero18.d=={((C,3),):lam} and lam
    f=univar(substitute(e[25],{A:ZERO,C:ZERO}),B)
    g=univar(substitute(e[30],{A:ZERO,C:ZERO}),B)
    assert not(substitute(e[25],{A:ZERO})-embed(f,B))
    cterm=substitute(e[30],{A:ZERO})-embed(g,B)
    eta=cterm.d.get(((C,5),),ZERO)
    assert not(cterm-varpow(C,5)*eta)
    u0,v0=bezout(f,g)
    print('zero-a Bezout verified, degrees',max(f),max(g),flush=True)
    zero_coeff={18:embed(v0,B)*varpow(C,2)*(-eta/lam),25:embed(u0,B),30:embed(v0,B)}
    U=sum((co*e[r] for r,co in zero_coeff.items()),PZERO)
    H=quotient_linear(PP.co(1)-U,A,ZERO)
    print('identity 1=U+a*H checked; monomials',len(U.d),len(H.d),flush=True)
    # Other fibre: no leading-coefficient inversion in the resultant step.
    red={r:source_reduced(e[r]) for r in [18,22,25]}
    assert {r:v[0] for r,v in red.items()}=={18:4,22:1,25:0}
    f1=red[18][1];aa=xcoeff(f1,1);bb=xcoeff(f1,0)
    assert not(f1-embed(aa)*PP.var(X)-embed(bb))
    rr={};brackets={}
    for r in [22,25]:
        q=red[r][1];cc=xcoeff(q,2);dd=xcoeff(q,1);ee=xcoeff(q,0)
        assert not(q-embed(cc)*varpow(X,2)-embed(dd)*PP.var(X)-embed(ee))
        rr[r]=add(add(mul(mul(aa,aa),ee),scale(mul(mul(aa,bb),dd),-1)),mul(mul(bb,bb),cc))
        brackets[r]=embed(mul(aa,cc))*PP.var(X)+embed(add(mul(aa,dd),scale(mul(bb,cc),-1)))
        assert not(embed(mul(aa,aa))*q-brackets[r]*f1-embed(rr[r]))
    ur,vr=bezout(rr[22],rr[25])
    print('two division-free degree-six resultants and their Bezout identity checked',flush=True)
    coefs={18:-embed(ur)*brackets[22]-embed(vr)*brackets[25],22:embed(mul(ur,mul(aa,aa))),25:embed(mul(vr,mul(aa,aa)))}
    assert not(sum((co*red[r][1] for r,co in coefs.items()),PZERO)-1)
    M=max(0,max(red[r][0]+3*dict(mon).get(T,0)-5*dict(mon).get(X,0) for r,co in coefs.items() for mon in co.d))
    lifted={}
    for r,co in coefs.items():
        lifted[r]=PZERO
        for mon,c in co.d.items():
            d=dict(mon);xx=d.get(X,0);tt=d.get(T,0)
            apow=M-red[r][0]+5*xx-3*tt
            assert apow>=0
            lifted[r]=lifted[r]+varpow(A,apow)*varpow(C,tt)*c
    local=sum((co*e[r] for r,co in lifted.items()),PZERO)
    D=quotient_linear(varpow(A,M)-local,B,b0)
    members={14:D/u14}
    members.update({r:varpow(A,2)*co for r,co in lifted.items()})
    N=M+2
    assert not(sum((co*e[r] for r,co in members.items()),PZERO)-varpow(A,N))
    print('GLOBAL polynomial membership a^N in the actual five-row ideal checked:',N,flush=True)
    print('base cofactor monomial counts', {r:len(co.d) for r,co in members.items()},flush=True)
    # Universal straight-line identity, not an exponentially expanded polynomial:
    # 1=U*sum_{j=0}^{N-1}(1-U)^j + H^N*a^N; 1-U=a*H.
    # Replacing U and a^N by the verified memberships gives 1 in the row ideal.
    print('PASS explicit all-strata straight-line unit certificate; both beta roots; fixed contact ONLY',flush=True)
    return {'power':N,'clear_power':M,'equations':e,'zero_cofactors':zero_coeff,'U':U,'H':H,'power_cofactors':members,
            'zero_bezout':(f,g,u0,v0),'resultant_bezout':(rr[22],rr[25],ur,vr)}


def native_source_row(source, drop):
    """Coefficient of t^(6-drop) in -4*t^6*Phi(source), independently."""
    out={}
    for (a,b,j),coefficient in source.items():
        weight=16*a-4*b-5*j
        if (weight+drop)%5:
            continue
        ell=(weight+drop)//5
        if 0<=ell<=a:
            power=j+ell
            out[power]=out.get(power,PZERO)-4*comb(a,ell)*coefficient
    return {i:c for i,c in out.items() if c}


def left_row_operations(cols):
    """Return U,rank with U*M in reduced row echelon form; verify U*M."""
    M=[[col.get(i,ZERO) for col in cols] for i in range(28)]
    original=[row[:] for row in M]
    U=[[ONE if i==j else ZERO for j in range(28)] for i in range(28)]
    rank=0
    for j in range(len(cols)):
        i=next((i for i in range(rank,28) if M[i][j]),None)
        if i is None:
            continue
        M[rank],M[i]=M[i],M[rank]
        U[rank],U[i]=U[i],U[rank]
        pivot=M[rank][j]
        M[rank]=[x/pivot for x in M[rank]]
        U[rank]=[x/pivot for x in U[rank]]
        for i in range(28):
            if i==rank or not M[i][j]:
                continue
            coefficient=M[i][j]
            M[i]=[x-coefficient*y for x,y in zip(M[i],M[rank])]
            U[i]=[x-coefficient*y for x,y in zip(U[i],U[rank])]
        rank+=1
    for i in range(28):
        for j in range(len(cols)):
            assert sum((U[i][k]*original[k][j] for k in range(28)),ZERO)==M[i][j]
    assert all(not x for row in M[rank:] for x in row)
    return U,rank


def verify_native_generators(result):
    """Audit critical rows by the full native Poisson bracket, not L_r."""
    reference=build(0,verbose=False)
    P0,Q0=reference[2],reference[3]
    source=native_bracket(result[2],result[3])
    functionals={}
    for drop in [14,18,22,25,30]:
        specs,cols=columns(drop)
        for spec,col in zip(specs,cols):
            comp,a,b,j=spec
            column={(a,b,j):PP.co(1)}
            bracket=native_bracket(column,Q0) if comp=='F' else native_bracket(P0,column)
            nativecol=native_source_row(bracket,drop)
            assert set(nativecol)==set(col)
            assert all(not(nativecol[i]-co) for i,co in col.items())
        U,rank=left_row_operations(cols)
        actual=native_source_row(source,drop)
        equations=[]
        for row in U[rank:]:
            equation=-sum((actual.get(j,PZERO)*co for j,co in enumerate(row) if co),PZERO)
            if equation:
                equations.append(equation)
                if drop not in functionals:
                    functionals[drop]=row
        expected=result[5][drop]
        assert len(equations)==len(expected)
        assert all(not(a-b) for a,b in zip(equations,expected))
        print('PASS native-source row functional',drop,'support',
              sum(bool(x) for x in functionals[drop]),flush=True)
    return functionals


def payload(cert,functionals):
    def up(p):
        return {str(i):[str(c.a),str(c.b)] for i,c in sorted(p.items())}
    return {'scope':'fixed source-contact sector of 004; NOT universal H9',
            'field_relation':'54 beta^2-36 beta+5=0',
            'variables':{'a':A,'b':B,'c':C},
            'power':cert['power'],'clear_power':cert['clear_power'],
            'equations':{str(r):v.to_json() for r,v in cert['equations'].items()},
            'zero_cofactors':{str(r):v.to_json() for r,v in cert['zero_cofactors'].items()},
            'U':cert['U'].to_json(),'H':cert['H'].to_json(),
            'power_cofactors':{str(r):v.to_json() for r,v in cert['power_cofactors'].items()},
            'zero_bezout':[up(p) for p in cert['zero_bezout']],
            'resultant_bezout':[up(p) for p in cert['resultant_bezout']],
            'native_row_functionals':{str(r):[[str(c.a),str(c.b)] for c in row]
                                      for r,row in functionals.items()},
            'straight_line_identity':'1=sum_r (B_r*sum_{j=0}^{35}(1-U)^j+H^36*Q_r)*E_r'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,help='write the exact finite certificate as JSON')
    args=parser.parse_args()
    result=build(30,verbose=False)
    cert=certificate(result)
    functionals=verify_native_generators(result)
    data=json.dumps(payload(cert,functionals),sort_keys=True,separators=(',',':'))+'\n'
    digest=hashlib.sha256(data.encode()).hexdigest()
    print('certificate SHA256',digest,flush=True)
    if args.output:
        args.output.write_text(data,encoding='utf-8')
    print('PASS fixed-contact full-source exclusion; no universal H9 claim',flush=True)


if __name__=='__main__':
    main()
