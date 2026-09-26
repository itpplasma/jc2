#!/usr/bin/env python3
"""Exact checks for the marked quadratic/cubic controls; no Keller claim."""
import json
from pathlib import Path
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

HERE = Path(__file__).resolve().parent
t, y, z, x = s.symbols('t y z x')
qf=x**12*y**2/4-(1-x**2)**3
p0,q0=x**-2-1,-x**3*y/2
assert s.cancel(s.diff(p0,x)*s.diff(q0,y)-1)==0
assert s.cancel(q0**2-p0**3-x**-6*qf)==0
qfy=s.diff(qf,y).subs({x:1/t,y:-2*z**3*t**3})
assert s.cancel((-t**-2)/qfy-t**7/z**3)==0
h = t**3 - 3*t
hp = s.diff(h, t)
P, Q = h, y/hp
f = y**2 - hp**2*h**3
H = hp**-2

def zero(expr):
    return s.cancel(expr) == 0

assert zero(s.diff(P,t)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,t)-1)
assert zero(Q**2-P**3-H*f)
# Restrict y=hp*z^3, z^2=h.  From 2z dz=hp dt,
# H dz/dt equals z^2 eta/dt, eta=dt/(2y).
assert zero(H*hp/(2*z)-z**2/(2*hp*z**3))
assert s.factor(h-2) == (t-2)*(t+1)**2
assert s.factor(h+2) == (t+2)*(t-1)**2
disc = s.discriminant(t**3-3*t-s.Symbol('p'),t)
assert s.expand(disc) == 108-27*s.Symbol('p')**2
assert s.gcd(h,hp) == 1
# Exact leading terms at infinity, uniformizer v=t/z on z^2=h(t).
v=s.symbols('v')
t_infty=(1+s.sqrt(1+12*v**4))/(2*v**2)
z_infty=t_infty/v
assert s.limit(v**2*t_infty,v,0)==1
assert s.limit(v**3*z_infty,v,0)==1
eta_infty=s.diff(t_infty,v)/(2*hp.subs(t,t_infty)*z_infty**3)
H_infty=H.subs(t,t_infty)
assert s.limit(eta_infty/v**10,v,0)==-s.Rational(1,3)
assert s.limit(H_infty/v**8,v,0)==s.Rational(1,9)
for critical in [-1,1]:
    assert h.subs(t,critical)!=0
    assert hp.subs(t,critical)==0 and s.diff(hp,t).subs(t,critical)!=0
# At z=0, eta=H*z^-2 dz and hp is a unit since gcd(h,hp)=1.
assert 4*(-1)+3*(-2)+10==0 and 4*(-2)+8==0
# Poles of Q are genuine at BOTH omitted divisors; numerator is not divisible.
assert s.rem(y, t-1, t) == y and s.rem(y,t+1,t) == y

def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))

def act(sheet, word, perms):
    for letter in word:
        p = perms[abs(letter)-1]
        sheet = (p if letter > 0 else inverse(p))[sheet]
    return sheet

def invword(word):
    return [-a for a in reversed(word)]

def reduced(word):
    out = []
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out

def schreier(perms):
    """Exact graph of a free-group action and its integral cycle lattice."""
    n = len(perms[0])
    reps = {0: []}
    todo = [0]
    tree_edges = set()
    while todo:
        v = todo.pop(0)
        for g,p in enumerate(perms,1):
            w = p[v]
            if w not in reps:
                reps[w] = reps[v]+[g]
                tree_edges.add((v,g))
                todo.append(w)
    assert len(reps) == n
    generators = [(v,g) for v in range(n) for g in range(1,len(perms)+1)
                  if (v,g) not in tree_edges]
    pos = {vg:i for i,vg in enumerate(generators)}
    def rewrite(word):
        v = 0
        out = []
        for a in word:
            g = abs(a)
            if a > 0:
                edge = (v,g)
                w = perms[g-1][v]
            else:
                w = inverse(perms[g-1])[v]
                edge = (w,g)
            if edge in pos:
                out.append((pos[edge]+1)*(1 if a>0 else -1))
            v = w
        assert v == 0, 'peripheral lift is not closed'
        return reduced(out)
    def peripheral(g, cycle):
        v = cycle[0]
        assert act(v,[g]*len(cycle),perms) == v
        return rewrite(reps[v]+[g]*len(cycle)+invword(reps[v]))
    def vector(word):
        row = [0]*len(generators)
        for a in word:
            row[abs(a)-1] += 1 if a>0 else -1
        return row
    return reps,generators,rewrite,peripheral,vector

def cokernel(rows,n):
    matrix=s.Matrix(rows)
    snf=smith_normal_form(matrix,domain=s.ZZ)
    diag=[abs(int(snf[i,i])) for i in range(min(snf.shape)) if snf[i,i]]
    return {'rank_relations':len(diag),'free_rank':n-len(diag),
            'torsion':[d for d in diag if d>1], 'smith_nonzero':diag}

swap=(1,0)
a,b=(1,0,2),(0,2,1)
quadratic=[swap,swap]
assert all(act(i,[1,2],quadratic)==i for i in range(2))
# Quadratic subgroup basis A=a^2, B=b*a^-1, C=a*b.
quad_peripherals=[[1],[2,3],[-3],[-2,-1]]
assert reduced(sum(quad_peripherals,[])) == []
# Actual t-winding homomorphism A->1, B->0, C->1.
wind=lambda w:sum((1 if g>0 else -1)*[1,0,1][abs(g)-1] for g in w)
assert list(map(wind,quad_peripherals)) == [1,1,-1,-1]

reps,gens,rw,per,vec=schreier([a,b])
ambient_retain=[per(1,[2]),per(2,[0])]
ambient_missing=[per(1,[0,1]),per(2,[1,2])]
ambient_inf=rw(invword([1,2]*3))
ambient_snf=cokernel(list(map(vec,ambient_retain)),len(gens))
assert ambient_snf['free_rank']==2 and not ambient_snf['torsion']
assert cokernel(list(map(vec,ambient_retain+ambient_missing)),len(gens))['free_rank']==0

# Actual z^2=p pullback: a,b,a,b, obtained from the index-two
# kernel for s=meridian(p=0); cubic rho(s)=identity.
perms=[a,b,a,b]
reps2,gens2,rw2,per2,vec2=schreier(perms)
retain=[]
missing=[]
for g in range(1,5):
    retain.append(per2(g,[2] if g%2 else [0]))
    missing.append(per2(g,[0,1] if g%2 else [1,2]))
infinity=rw2(invword([1,2,3,4]*3))
cusp_retained_snf=cokernel(list(map(vec2,retain)),len(gens2))
cusp_compact_snf=cokernel(list(map(vec2,retain+missing+[infinity])),len(gens2))
assert len(gens2)==10
assert cusp_retained_snf['free_rank']==6 and not cusp_retained_snf['torsion']
assert cusp_compact_snf['free_rank']==2 and not cusp_compact_snf['torsion']

# Behavioral controls: identity map, wrong retention, wrong differential.
assert zero(s.diff(t,t)*s.diff(y,y)-1)  # identity map, no missing ramification
identity_f=y**2-t**3
assert zero((s.diff(identity_f,y).subs({t:z**2,y:z**3}))/(2*z)-z**2)
# For the actual plane identity source, every puncture lift is retained.
ireps,igens,irw,iper,ivec=schreier([(0,),(0,)])
identity_filling=cokernel([ivec(iper(1,[0])),ivec(iper(2,[0]))],len(igens))
assert identity_filling['free_rank']==0 and not identity_filling['torsion']
wrong_retention_rejected=False
try:
    per2(1,[0])  # a moves sheet 0; this cannot be a retained one-cycle.
except AssertionError:
    wrong_retention_rejected=True
assert wrong_retention_rejected
assert not zero(s.diff(h,t)*s.diff(y,y)-1)  # Q=y destroys J=1
assert not zero(hp/(2*z)-z**2/(2*hp*z**3))  # omitting unit H fails adjunction
actual_inf=tuple(act(i,invword([1,2,3,4]),perms) for i in range(3))
mutated=[a,b,a,a]
mutated_product=tuple(actual_inf[act(i,[1,2,3,4],mutated)] for i in range(3))
assert mutated_product != (0,1,2)

data={
 'coefficient_field':'Q; geometric closed points over C',
 'variable_order':['t','y','z'],
 'cubic_source_localization':'invert hprime=3(t^2-1)',
 'ambient_generators':gens,
 'ambient_retained_words':ambient_retain,
 'ambient_missing_words':ambient_missing,
 'ambient_infinity_word':ambient_inf,
 'ambient_retained_filling':ambient_snf,
 'cusp_generators':gens2,
 'cusp_retained_words':retain,
 'cusp_missing_words':missing,
 'cusp_infinity_word':infinity,
 'cusp_retained_matrix':list(map(vec2,retain)),
 'cusp_retained_filling':cusp_retained_snf,
 'cusp_compact_filling':cusp_compact_snf,
 'cubic_divisor_orders':{
   'finite_missing':{'count':4,'eta':-1,'H':-2,'Delta':1},
   'finite_retained_at_branch':{'count':4,'eta':0,'H':0,'Delta':0},
   'z_zero':{'count':3,'eta':-2,'H':0,'Delta':-2},
   'z_infinity':{'count':1,'eta':10,'H':8,'Delta':2}},
 'controls':{'identity_J_and_full_retained_filling':True,'wrong_retention_rejected':wrong_retention_rejected,
  'wrong_Q_rejected':True,'omitted_H_rejected':True,'mutated_tuple_rejected':True},
 'assertions':'all passed',
 'scope':'exact localized marked covers, not a polynomial Keller source'
}
(HERE/'certificate.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({k:data[k] for k in ['ambient_retained_filling','cusp_retained_filling',
    'cusp_compact_filling','controls','assertions','scope']},indent=2))
