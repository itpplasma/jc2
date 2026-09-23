#!/usr/bin/env python3
"""Exact checks for the (4,10) cusp ceiling (bl2-r6b-410-cusp-ceiling).
Part A (H-method, case ord p=2, p=t^2+t^3+b t^4): row reduction, the N=17
determinant, N>=19 exclusion, j>=3 => N<=13 and j>=5 => N<=11 by Groebner.
Part B (independent oracles): deck-involution order and divided-difference
resultant conductor for extremal examples, field-gcd birationality, symbolic
infinity coefficients by a second inversion (infinity_j.py).
Part C: remaining cases (a=0; ord p=3; ord p=4) by the involution oracle."""
import json, sympy as sp
t,s,b,h3,h4,z,u=sp.symbols('t s b h3 h4 z u')
out={}
p=t**2+t**3+b*t**4
P=[sp.Integer(1)]
for k in range(1,11): P.append(sp.expand(P[-1]*p))
co=lambda e,m: sp.Poly(e,t).coeff_monomial(t**m)
# --- Part A: solve h5,h6,h7,h8,h9 from rows 11,12,14,16,18; keep odd rows 13,15,17.
hs={3:h3,4:h4}
def row(m): return sp.expand(sum(hs[k]*co(P[k],m) for k in hs))
for k,m in [(5,11),(6,12),(7,14),(8,16),(9,18)]:
    lead=co(P[k],m); assert lead in (1,5)  # p^5 at t^11 has coefficient 5; p^k at t^(2k) is 1
    hk=sp.Symbol('hk'); hs[k]=hk
    sol=sp.solve(row(m),hk)[0]; hs[k]=sp.expand(sol)
    if m==14: r13=row(13)
    if m==16: r15=row(15)
    if m==18: r17=row(17)
# r13 must be computed after h6 only: row 13 involves h3..h6 (p^7 starts at t^14)
Mx=sp.Matrix([[sp.expand(r).coeff(v) for v in (h3,h4)] for r in (r13,r15,r17)])
assert all(sp.expand(r-(Mx[i,0]*h3+Mx[i,1]*h4))==0 for i,r in enumerate((r13,r15,r17)))
g13=sp.gcd(Mx[0,0],Mx[0,1])
d17=sp.factor(Mx.extract([0,1],[0,1]).det())
d_all=sp.factor(sp.gcd(sp.gcd(d17,Mx.extract([0,2],[0,1]).det()),Mx.extract([1,2],[0,1]).det()))
out['row13_gcd']=str(sp.factor(g13)); out['det_rows13_15']=str(d17); out['gcd_minors_13_15_17']=str(d_all)
print(json.dumps(out,indent=1))
# --- Part A2: infinity coefficients (formulas from inf_formulas.py, homogenised by c10)
from inf_formulas import formulas, p2 as P2, p3 as P3, p4 as P4, c as C
F=formulas(5)
h1s,h2s=sp.symbols('h1s h2s')
H5=sp.expand(h1s*P[1]+h2s*P[2]+h3*P[3]+h4*P[4]+hs[5]*P[5])
qc=[co(H5,m) for m in range(11)]
def homog(expr,deg):
    sub={P2:1,P3:1,P4:b}; sub.update({C[k]:qc[k]/qc[10] for k in range(1,10)})
    return sp.expand(sp.cancel(expr.subs(sub)*qc[10]**deg))
A1=homog(F[1],1); A3=homog(F[3],3)
assert sp.expand(A1-(qc[10]-sp.Rational(2,5)*b*qc[9]))==0
def unit(gens,vars_):
    G=sp.groebner(gens,*vars_,order='grevlex'); return list(G.exprs)==[1]
# G1 (j>=3, N>=15): r13=0, a1=0, c10 != 0, b != 0
out['G_j3_N15_unit']=unit([r13,A1,qc[10]*z-1,b*u-1],(z,u,h1s,h2s,h3,h4,b))
# G2 (j>=5, N>=13): a1=0, a3=0, c10 != 0, b != 0 (no odd-row condition at N=13)
out['G_j5_N13_unit']=unit([A1,A3,qc[10]*z-1,b*u-1],(z,u,h1s,h2s,h3,h4,b))
# a1 on the N>=15 line is the constant 221/3 times c10^0 ... recorded as a ratio
lineN15={h3:Mx[0,1],h4:-Mx[0,0]}
out['a1_on_N15_line']=str(sp.factor(sp.cancel(A1.subs(lineN15)/qc[10].subs(lineN15))))
print(json.dumps({k:out[k] for k in ('G_j3_N15_unit','G_j5_N13_unit','a1_on_N15_line')},indent=1))
# --- Part B: independent oracles on explicit curves (no H-method input)
from ts import involution, order, powr
from infinity_j import infinity_coeffs
R=sp.Rational
def verify(name,pp,qq,nser=22):
    pp=sp.expand(pp); qq=sp.expand(qq)
    Pp,Pq=sp.Poly(pp,t),sp.Poly(qq,t)
    assert (Pp.degree(),Pq.degree())==(4,10) and pp.subs(t,0)==0 and qq.subs(t,0)==0
    lc=Pp.coeff_monomial(t**2); f=[sp.Integer(0)]*(5); f[2:]=[Pp.coeff_monomial(t**k)/lc for k in (2,3,4)]
    S=involution(f,nser)
    cq=[Pq.coeff_monomial(t**k) for k in range(11)]
    D=[0]*nser
    for k in range(1,11):
        Sk=powr(S,k,nser); D=[sp.expand(x+cq[k]*y) for x,y in zip(D,Sk)]
    for k in range(1,11): D[k]-=cq[k]
    Nord=order(D)
    ps,qs=pp.subs(t,s),qq.subs(t,s)
    fg=sp.Poly(ps-pp,s,domain=sp.QQ.frac_field(t)).gcd(sp.Poly(qs-qq,s,domain=sp.QQ.frac_field(t))).monic().as_expr()
    g0=Pp.gcd(Pq).monic().as_expr()
    DP=sp.cancel((ps-pp)/(s-t)); DQ=sp.cancel((qs-qq)/(s-t))
    rr=sp.Poly(sp.resultant(DP,DQ,s),t); cond=min(m[0] for m,_ in rr.terms())
    a=infinity_coeffs(pp,qq,5)
    jj=next((i for i in (1,3,5) if a[i]!=0),'>=7')
    rec={'N_involution':Nord,'conductor_resultant':cond,'field_gcd':str(fg),'origin_gcd':str(g0),
         'a1,a3,a5':[str(a[1]),str(a[3]),str(a[5])],'j':jj}
    assert fg==s-t and g0==t**2 and cond==Nord-1
    out[name]=rec; return rec
b0=R(-3,20); pX=t**2+t**3+b0*t**4
qX=-R(1656,3125)*t**10-R(1,125)*t**9+R(2523,1000)*t**8+3*t**7+t**6
verify('extremal_2_17',pX,qX)
# j=3, N=13: b=1, h3=1; h4,h5 from row 11 and a1=0
p1=t**2+t**3+t**4; hh4,hh5=sp.symbols('hh4 hh5')
H1=sp.expand(p1**3+hh4*p1**4+hh5*p1**5)
c1=[sp.Poly(H1,t).coeff_monomial(t**m) for m in range(12)]
sol=sp.solve([c1[11],5*c1[10]-2*c1[9]],[hh4,hh5],dict=True)[0]
q1=sum(c1[m].subs(sol)*t**m for m in range(11))
verify('sharp_j3_2_13',p1,q1)
# j=5, N=11: b=-3, H=p^3+(5/4)p^4+(39/10)p^5 (found by find_examples.py)
p5=t**2+t**3-3*t**4; H5x=sp.expand(p5**3+R(5,4)*p5**4+R(39,10)*p5**5)
q5=sum(sp.Poly(H5x,t).coeff_monomial(t**m)*t**m for m in range(11))
verify('sharp_j5_2_11',p5,q5)
out['q_examples']={'j3_N13':str(sp.expand(q1)),'j5_N11':str(sp.expand(q5))}
print(json.dumps({k:out[k] for k in ('extremal_2_17','sharp_j3_2_13','sharp_j5_2_11','q_examples')},indent=1))
# --- Part C: remaining local cases by the involution oracle (symbolic coefficients)
cs=sp.symbols('d3:11')
# (C1) a=0: p=t^2+b t^4 has involution exactly -t, so N = first odd k with c_k != 0 (<=9).
S0=involution([0,0,1,0,b],14); assert S0[1]==-1 and all(x==0 for x in S0[2:])
out['case_a0_involution']='-t exactly'
# (C2) ord p=4: p=t^4, q=t^2+sum d_k t^k with first odd d_k at k: ord(sigma_q^4-t^4)=k+2, coeff 4 d_k
recs={}
for k in (3,5,7,9):
    f=[0,0,1]+[ (cs[m-3] if (m%2==0 or m>=k) else 0) for m in range(3,11)]
    Sq=involution(f,k+4); D4=powr(Sq,4,k+4); D4[4]-=1
    o=order(D4); recs[k]=(o,str(sp.factor(D4[o])))
    assert o==k+2 and sp.expand(D4[o]-4*cs[k-3])==0
out['case_ordp4']=recs
# (C3) ord p=3, ord q=2: p o sigma_q - p = -2 p3 t^3 + ..., N=3
Sq=involution([0,0,1]+list(cs),6); p3s=sp.Symbol('p3s')
Dp=[sp.expand(p3s*x) for x in powr(Sq,3,6)]; Dp[3]-=p3s
assert order(Dp)==3 and sp.expand(Dp[3]+2*p3s)==0
out['case_ordp3']='N=3'
# (C4) infinity coefficients with p3=0 (cases C1,C2): a1=-(2/5)p4 c9, and at c9=0: a3=-(2/5) p4 c7
assert sp.expand(F[1].subs(P3,0)+R(2,5)*P4*C[9])==0
assert sp.expand(F[3].subs({P3:0,C[9]:0})+R(2,5)*P4*C[7])==0
out['case_p3zero_infinity']='a1=-2/5 p4 c9; a3|c9=0 = -2/5 p4 c7'
# --- Control: non-birational even pair satisfies the H-premise to all orders
pe=t**2+t**4; qe=sp.expand(pe**2+pe**5/(1)) ; qe=sp.expand(qe-pe**5+t**10+2*t**8)  # even, deg 10
Se=involution([0,0,1,0,1],24); De=[0]*24
for k in range(1,11):
    ck=sp.Poly(qe,t).coeff_monomial(t**k); Sk=powr(Se,k,24); De=[sp.expand(x+ck*y) for x,y in zip(De,Sk)]
    De[k]-=ck
ge=sp.Poly(pe.subs(t,s)-pe,s,domain=sp.QQ.frac_field(t)).gcd(sp.Poly(qe.subs(t,s)-qe,s,domain=sp.QQ.frac_field(t))).monic()
out['nonbirational_even_control']={'q':str(qe),'order':str(order(De)),'field_degree':ge.degree()}
assert order(De) is None and ge.degree()==2
print(json.dumps({k:out[k] for k in ('case_a0_involution','case_ordp4','case_ordp3','case_p3zero_infinity','nonbirational_even_control')},indent=1))
json.dump({'status':'PASS','checks':out},open('checks.json','w'),indent=1)
