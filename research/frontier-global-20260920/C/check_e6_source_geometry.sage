from sage.all import *
import hashlib, re, time

S.<t> = QQ[]
R.<p,q> = QQ[]
T.<P,Q,x> = QQ[]

# Literal graph-dual seed.
f = x^5-QQ(5)/3*x^4
alpha = -f.derivative(x)(x=t)
beta = t*f.derivative(x)(x=t)-f(x=t)

# Fable's selected normalization.
pf = t^4/4-t^3/3
qf = t^5/5-t^4/4
assert alpha == -20*pf and beta == 20*qf

def implicit(a,b):
    return R((P-a(x)).resultant(Q-b(x),x)(p,q,0))

Fdual = implicit(S(alpha),S(beta))
Ffable = implicit(pf,qf)
# Compare after primitive normalization, avoiding any unsupported bihomogeneity.
transported = R(Fdual(p=-20*p,q=20*q))
assert transported/Ffable in QQ

print('alpha,beta:',alpha,beta)
print('Ffable:',Ffable)
print('Fdual:',Fdual)
print('transport scalar:',transported/Ffable)
print('degrees:',Ffable.degree(),Ffable.degree(p),Ffable.degree(q))
fac=Ffable.factor()
print('squarefree:',Ffable.is_squarefree(),'factorization:',fac)
assert len(fac)==1 and fac[0][1]==1

# Birationality: t is the tangent slope dq/dp on the dense smooth locus.
Fp=Ffable.derivative(p); Fq=Ffable.derivative(q)
assert S(Fp(p=pf,q=qf) + t*Fq(p=pf,q=qf)) == 0
assert Fq(p=pf,q=qf) != 0
print('inverse on dense locus: t=-F_p/F_q verified; denominator pullback=',Fq(p=pf,q=qf).factor())

# Projective closure and points at infinity.
H.<pp,qq,w> = QQ[]
d=Ffable.degree()
Fh=sum(QQ(c)*pp^i*qq^j*w^(d-i-j)
       for (i,j),c in Ffable.dict().items())
Finf=H(Fh(w=0))
print('homogenization:',Fh)
print('infinity form:',Finf.factor())

# Projection exceptional polynomial exactly as Sage's x-axis projection starts:
# leading q coefficient and resultant_q(F,F_q).
lead=Ffable.coefficient(q^Ffable.degree(q))
disc=Ffable.resultant(Fq,q)
print('q-degree/leading coefficient:',Ffable.degree(q),lead.factor())
print('projection resultant squarefree factorization:',disc.factor())

# Replay the precise unsimplified Sage call made by strata_curves.sage.
C=Curve(Ffable)
start=time.time()
G=C.fundamental_group(simplified=False)
rels=[re.sub(r'x(\d+)',lambda m:'F.'+str(int(m.group(1))+1),str(r))
      for r in G.relations()]
raw=('F := FreeGroup(%s);;\nrels := [ %s ];;\nG := F/rels;;\n' %
     (G.ngens(),', '.join(rels)))
repo='research/unblock-round-20260920/torsion/sage/G_e6_cusp45_full.g'
frozen=open(repo).read()
print('ZVK seconds:',time.time()-start)
print('raw ngens,nrels:',G.ngens(),len(G.relations()))
print('raw exact file equality:',raw==frozen)
frozen_body=frozen.split('rels := [ ',1)[1].split(' ];;',1)[0]
frozen_rels=frozen_body.split(', ')
print('raw relator multiset equality:',sorted(rels)==sorted(frozen_rels))
assert sorted(rels)==sorted(frozen_rels)
print('raw sha256:',hashlib.sha256(raw.encode()).hexdigest())
print('frozen sha256:',hashlib.sha256(frozen.encode()).hexdigest())
if raw != frozen:
    print('raw presentation:',raw)
