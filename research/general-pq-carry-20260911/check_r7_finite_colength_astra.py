#!/usr/bin/env python3
"""R7-1 exact scope audit. Predictions, frozen before the checks:
P1 d=3, x=1/5: q=y^3+c, A=-q^2/4 solves the ORIGINAL square equation
   for arbitrary c, including c!=0; b=mu0=mu1=0.
P2 The COMPLETE d=3 locus is {q1=0} at x=1/5 and {q1=c=0}
   at x=2/5. The two elimination resultants are the integers below.
P3 Perturbing the family with q1=1,c=0 fails a retained residual row.
P4 At d=4 the complete Hilbert function has colength66/topweight14;
   b2 has ranks18->19 and b3 has full rank36, at both embeddings.
P5 At d=4 the first THREE rows R8,R9,R10 already force the origin:
   fixed minors at weights21..24 have the nonzero residues below.
P6 At d=4..6 the original-square convolution constructor agrees with
   an independent SymPy Poly-in-y oracle, including c=0 and all-zero
   strata. This tests the construction, NOT finite colength at d=5,6.
No Groebner bases, no repository imports, no numerical tolerances.
All polynomial equations are recomputed from the dictionary (9),(11),
not from the miner's displayed recurrence or rows. Finite checks only.
"""
from time import perf_counter
from functools import lru_cache
from sympy.polys.rings import ring
import signal
import sympy as S

Y, U, C = S.symbols('y q1 c')
COUNT = 0

def require(name, condition):
    global COUNT
    if not condition:
        raise AssertionError('FAIL: ' + name)
    COUNT += 1
    print('PASS: ' + name, flush=True)

def square_error(q, a, b, mu1, mu0):
    return S.expand(6*(a-q**2/4+C*q/4-b*Y/6)**2
        -4*Y*a*S.diff(a,Y)-6*(C*q/4-b*Y/6)**2
        +b*Y*q**2-3*mu1*Y**2*q+6*mu0*Y**3)

def definition_solve_d3(lam):
    """Descend the coefficients of the original equation, independently."""
    ac = S.symbols('a1:5')
    b = S.Symbol('b')
    q = Y**3+U*Y**2+C
    a = lam*Y**6+sum(ac[r-1]*Y**(6-r) for r in range(1,5))
    a += b*Y-C**2/4
    err = S.Poly(square_error(q,a,b,-C*ac[-1]/3,b*ac[-1]/3),Y)
    sol = {}
    for r,v in enumerate((*ac,b),1):
        row = S.expand(err.nth(12-r).subs(sol))
        pivot = row.coeff(v)
        require(f'd3 lambda={lam}: scalar pivot r={r}',
                pivot != 0 and not pivot.free_symbols)
        sol[v] = S.expand(S.cancel(-row.subs(v,0)/pivot))
    a = S.expand(a.subs(sol))
    err = S.Poly(square_error(q,a,sol[b],-C*sol[ac[-1]]/3,
                              sol[b]*sol[ac[-1]]/3),Y)
    require(f'd3 lambda={lam}: all non-residual rows zero',
            all(err.nth(k)==0 for k in range(13) if k not in (4,5,6)))
    return a,sol[b],[err.nth(12-e) for e in (6,7,8)]

def primitive_c(poly):
    p = S.Poly(poly,C).clear_denoms()[1].primitive()[1]
    return p.monic()*p.LC() if p.LC()>0 else -p

def check_d3():
    q = Y**3+C
    a = -q**2/4
    require('d3 entire c-axis: ORIGINAL square identity',
            square_error(q,a,0,0,0)==0)
    require('d3 entire c-axis: all initial conditions',
            q.subs(Y,0)==C and S.diff(q,Y).subs(Y,0)==0
            and a.subs(Y,0)==-C**2/4
            and S.diff(a,Y).subs(Y,0)==0
            and C*S.diff(a,Y,2).subs(Y,0)==0)
    expected = (S.Integer(1025),
        S.Integer(7323721655258186443534573944585584640000))
    for i,(x,lam) in enumerate(((S.Rational(1,5),-S.Rational(1,4)),
                                (S.Rational(2,5),S.Rational(1,12)))):
        require(f'd3 x={x}: c4 and lambda dictionary',
            x*x-S.Rational(3,5)*x+S.Rational(2,25)==0
            and (15*x-S.Rational(21,4))/9==lam
            and -18*lam*lam-3*lam+S.Rational(3,8)==0)
        a,b,rows = definition_solve_d3(lam)
        require(f'd3 x={x}: b vanishes on q1=0',b.subs(U,0)==0)
        p0,p1 = [primitive_c(r.subs(U,1)) for r in rows[:2]]
        require(f'd3 x={x}: nonzero exact resultant',
                S.resultant(p0.as_expr(),p1.as_expr(),C)==expected[i])
        require(f'd3 x={x}: all residual weights retained',
            all(all(sum(p*w for p,w in zip(mon,(1,3)))==e
                for mon in S.Poly(row,U,C).monoms())
                for e,row in zip((6,7,8),rows)))
        axis = [S.expand(r.subs(U,0)) for r in rows]
        require(f'd3 x={x}: exact zero-coordinate stratum',
                axis==([0,0,0] if i==0 else [16*C**2/25,0,0]))
        require(f'd3 x={x}: perturbed family rejected by full rows',
                any(r.subs({U:1,C:0})!=0 for r in rows))



def build(d):
    """Full parameter polynomials, using the original square, not H_r."""
    K=S.QQ.algebraic_field(S.sqrt(3*d))
    rr=ring(','.join([f'q{i}' for i in range(1,d-1)]+['c']),K)
    R=rr[0]; gens=rr[1:]; c=gens[-1]; L=4*d+1
    z=lambda:[R.zero for _ in range(L)]
    def scale(a,s): return [x*s for x in a]
    def add(*args): return [sum((a[i] for a in args),R.zero) for i in range(L)]
    def mul(a,b):
        o=z()
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b[:L-i]):
                    if y: o[i+j]+=x*y
        return o
    def shift(a,k): return [R.zero]*k+a[:L-k]
    def error(q,a,b=R.zero,m1=R.zero,m0=R.zero):
        q2=mul(q,q); h=scale(q,c/4); h[1]-=b/6
        inner=add(a,scale(q2,-S.Rational(1,4)),h)
        der=[(i+1)*a[i+1] for i in range(L-1)]+[R.zero]
        e=add(scale(mul(inner,inner),6),scale(shift(mul(a,der),1),-4),
              scale(mul(h,h),-6),scale(shift(q2,1),b),
              scale(shift(q,2),-3*m1))
        e[3]+=6*m0
        return e
    q=z();q[d]=R.one;q[0]=c
    for i,qi in enumerate(gens[:-1],1):q[d-i]=qi
    a=z();a[2*d]=R.ground_new(K.from_sympy((3+2*S.sqrt(3*d))/(12-16*d)))
    a[0]=-c*c/4
    for k in range(2*d-1,1,-1):
        e0=error(q,a)[2*d+k]
        trial=list(a);trial[k]+=1
        delta=error(q,trial)[2*d+k]-e0
        assert delta.is_ground and delta
        a[k]=-e0.quo_ground(delta.get((0,)*len(gens)))
    e0=error(q,a)[2*d+1]
    trial=list(a);trial[1]+=1
    delta=error(q,trial,R.one)[2*d+1]-e0
    assert delta.is_ground and delta
    b=-e0.quo_ground(delta.get((0,)*len(gens)))
    a[1]=b;m1=-c*a[2]/3;m0=b*a[2]/3
    ee=error(q,a,b,m1,m0)
    assert all(v==0 for k,v in enumerate(ee) if not (4<=k<=2*d))
    return R,gens,{e:ee[4*d-e] for e in range(2*d,4*d-3)},b,q,a,ee,m1,m0


@lru_cache(None)
def mons(ws,t):
    if len(ws)==0:return ((),) if t==0 else ()
    return tuple((i,)+a for i in range(max(-1,t//ws[0])+1)
                 for a in mons(ws[1:],t-i*ws[0]))
def rmod(q,p):return int(q.numerator)%p*pow(int(q.denominator)%p,-1,p)%p

def conv(q,root,p):
    a=0
    for coeff in q.to_list():a=(a*root+rmod(coeff,p))%p
    return a

def columns(ws,polys,t,root,p):
    mm=mons(tuple(ws),t);pos={a:i for i,a in enumerate(mm)};cc=[]
    for e,f in polys.items():
        dd={a:conv(q,root,p) for a,q in f.items()}
        for a in mons(tuple(ws),t-e):
            col=[0]*len(mm)
            for bb,k in dd.items():col[pos[tuple(x+y for x,y in zip(a,bb))]]=k
            cc.append(col)
    return mm,cc

def rank(cols,p):
    pivots={}
    for col in cols:
        v=list(col)
        for k,pv in sorted(pivots.items()):
            b=v[k]
            if b:
                v=[(x-b*y)%p for x,y in zip(v,pv)]
        k=next((i for i,x in enumerate(v) if x),None)
        if k is not None:
            inv=pow(v[k],-1,p);pivots[k]=[x*inv%p for x in v]
    return len(pivots)


# All monomials are ordered by increasing exponent tuples. For a row
# block, columns are ordered by increasing row weight, then multiplier.
PREFIX_COLUMNS = {
    21: tuple(range(28))+tuple(range(32,40)),
    22: tuple(range(32))+tuple(range(36,46)),
    23: tuple(range(34))+tuple(range(40,48)),
    24: tuple(range(39))+tuple(range(45,55)),
}
PREFIX_DETS = {
    14122: (25960,20105,1200,28026),
    15949: (21536,5726,26533,24893),
}
HF4 = (1,1,2,2,4,4,6,6,8,7,8,6,6,3,2,0,0,0,0)

def determinant_mod(rows, p):
    """Independent row-elimination oracle, not the column-rank routine."""
    m = [list(row) for row in rows]
    n = len(m)
    if any(len(row)!=n for row in m):
        raise ValueError('The prescribed minor must be square.')
    ans = 1
    for k in range(n):
        z = next((i for i in range(k,n) if m[i][k] % p),None)
        if z is None:
            return 0
        if z!=k:
            m[z],m[k] = m[k],m[z]
            ans = -ans
        ans = ans*m[k][k] % p
        inv = pow(m[k][k],-1,p)
        for i in range(k+1,n):
            c = m[i][k]*inv % p
            for j in range(k+1,n):
                m[i][j] = (m[i][j]-c*m[k][j]) % p
            m[i][k] = 0
    return ans % p

def at_point(poly, values, field):
    out = field.zero
    for exponents, coefficient in poly.items():
        factor = 1
        for val,ex in zip(values,exponents):
            factor *= val**ex
        out += coefficient*field.convert(factor)
    return out

def original_poly_oracle(data, values):
    """SymPy Poly operations independent of the list-convolution solver."""
    R,gens,rows,b,q,a,ee,m1,m0 = data
    K = R.domain
    ev = lambda f: at_point(f,values,K)
    def py(seq):
        return S.Poly.from_dict({(i,):ev(f) for i,f in enumerate(seq) if f},
                                Y,domain=K)
    def con(value):
        return S.Poly.from_dict({(0,):value},Y,domain=K)
    q,a,e = py(q),py(a),py(ee)
    y = S.Poly(Y,Y,domain=K)
    c,b,m1,m0 = con(K.convert(values[-1])),con(ev(b)),con(ev(m1)),con(ev(m0))
    h = (c*q).quo_ground(4)-(b*y).quo_ground(6)
    other = (6*(a-(q*q).quo_ground(4)+h)**2-4*y*a*a.diff()-6*h*h
             +b*y*q*q-3*m1*y*y*q+6*m0*y*y*y)
    return other==e

def check_d4(data):
    R,gg,rr,b,*_ = data
    p = 30071
    roots = S.sqrt_mod(12,p,all_roots=True)
    require('d4: defined split prime and both embeddings',
            S.isprime(p) and roots==[14122,15949])
    for root in roots:
        hf = []
        for t in range(19):
            mm,cc = columns((1,2,4),rr,t,root,p)
            rk = rank(cc,p)
            # Full column rank or full row rank gives a matching
            # characteristic-zero bound; no modular upper-rank inference.
            require(f'd4 w={root}, weight={t}: extremal rank bound',
                    rk==min(len(mm),len(cc)))
            hf.append(len(mm)-rk)
        require(f'd4 w={root}: exact HF, colength66, topweight14',
                tuple(hf)==HF4 and sum(hf)==66)
        for t in (14,21):
            mm,cc = columns((1,2,4),rr,t,root,p)
            target = b**(t//7)
            pv = [conv(target.get(a,R.domain.zero),root,p) for a in mm]
            require(f'd4 w={root}: b^{t//7} certificate ranks',
                    (len(mm),len(cc),rank(cc,p),rank(cc+[pv],p))
                    == ((20,18,18,19) if t==14 else (36,65,36,36)))
        prefix = {e:rr[e] for e in (8,9,10)}
        for i,t in enumerate(range(21,25)):
            mm,cc = columns((1,2,4),prefix,t,root,p)
            ii = PREFIX_COLUMNS[t]
            mat = [[cc[j][k] for j in ii] for k in range(len(mm))]
            require(f'd4 w={root}: prescribed prefix minor weight={t}',
                len(ii)==len(mm) and determinant_mod(mat,p)==PREFIX_DETS[root][i])
    t = S.Symbol('t')
    hilbert = S.Poly(S.cancel((1-t**8)*(1-t**9)*(1-t**10)
                              /((1-t)*(1-t**2)*(1-t**4))),t)
    require('d4 prefix regular sequence: Hilbert calibration90/20',
            hilbert.degree()==20 and hilbert.eval(1)==90)

def main():
    start = perf_counter()
    check_d3()
    for d in range(4,7):
        data = build(d)
        R,gg,rr,b,*_ = data
        weights = tuple(range(1,d-1))+(d,)
        require(f'd={d}: all generic row weights',
            all(all(sum(i*w for i,w in zip(mon,weights))==e for mon in f)
                for e,f in rr.items()))
        dense = tuple((-1)**i*(i+1) for i in range(d-2))
        cases = (dense+(0,),dense+(2,),(0,)*(d-1),(0,)*(d-2)+(1,))
        require(f'd={d}: independent original-square oracle, four strata',
                all(original_poly_oracle(data,v) for v in cases))
        if d==4:
            check_d4(data)
    print(f'{COUNT} PASS, 0 FAIL; {perf_counter()-start:.3f} seconds')

if __name__=='__main__':
    signal.signal(signal.SIGALRM,
        lambda *_: (_ for _ in ()).throw(TimeoutError('58 second cap')))
    signal.alarm(58)
    main()
