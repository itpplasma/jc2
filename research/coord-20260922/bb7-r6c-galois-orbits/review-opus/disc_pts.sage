# Reviewer oracle step 1: exact discriminant points of F(a,x,y) over K=Q(a), a a root of Q2.
import sys, time
t0=time.time(); ri=int(sys.argv[1])
A.<z>=QQ[]; mp=z^4 - 3305620/81001*z^3 + 50314300/81001*z^2 - 338142000/81001*z + 846810000/81001
print("Q2 irreducible:", mp.is_irreducible())
r0=mp.roots(ComplexField(200))[ri][0]; print("a =",CC(r0))
K.<a>=NumberField(mp, embedding=r0)
R.<T,x,y>=K[]
p=T^4+4*T
q=(T^14+14*T^11+70*T^8+140*T^5+70*T^2)+(-3*a/10)*(T^10+10*T^7+30*T^4+20*T)+a*(T^6+6*T^3+6)+(70-6*a)*T^2
F=(p-x).resultant(q-y,T)
S.<x,y>=K[]; F=S(F); X,Y=x,y
print("deg_Y",F.degree(Y)," lc_Y",F.polynomial(Y).leading_coefficient()," tdeg",F.total_degree())
Ux.<u>=K[]
D=F.polynomial(Y).discriminant(); D=Ux(D.list())
print("deg D",D.degree()," t=%.1f"%(time.time()-t0))
sf=D.squarefree_decomposition()
print("squarefree mults",[(g.degree(),e) for g,e in sf]," t=%.1f"%(time.time()-t0))
pts=[]
for g,e in sf:
    gC=g.change_ring(ComplexField(200)) if False else PolynomialRing(ComplexField(200),'w')([c.polynomial()(r0) for c in g.list()])
    for r,m in gC.roots(): pts.append((r,e))
print("npts",len(pts))
save(([ (complex(r),e) for r,e in pts], [[complex(c.polynomial()(r0)) for c in Ux(F.polynomial(Y)[k].list()).list()] if F.polynomial(Y)[k]!=0 else [0j] for k in range(5)]), "disc_%d.sobj"%ri)
for r,e in pts: print("  %.6f %+.6fi  mult %d"%(r.real(),r.imag(),e))
