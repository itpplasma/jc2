# Reviewer's own ZvK presentation (monodromy of straight lassos under the inverse-distance isotopy),
# used only to validate the oracle's transport + word reader against the author's Sage low-index counts.
import sys, numpy as np
sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2] if len(sys.argv)>2 else '0.7-1.1j']
import oracle as O
from oracle import *
disc={'B4':[-2.0,0.0,2.0],'L5':[-2.0,2.0,11/8]}[O.name]
T0=troots(O.X0); T0=T0[np.argsort(Y(T0).real)]; r0=Y(T0)
B=r0.real.mean()-100j; sep=min(abs(r0[i]-r0[j]) for i in range(3) for j in range(i)); rho=0.2*sep
def lasso(k):
    u=(r0[k]-B)/abs(r0[k]-B); q=r0[k]-rho*u
    seg=[B+(q-B)*s for s in np.linspace(0,1,400)]
    return seg+circ(r0[k],rho,np.angle(-u),np.angle(-u)+2*np.pi,128)[1:]+seg[::-1][1:]
def gw(w): return '*'.join('g%d%s'%(abs(a),'' if a>0 else '^-1') for a in w) or 'One(F)'
rels=[]
for d in disc:
    R=0.25; u=(O.X0-d)/abs(O.X0-d)
    xp=[O.X0,d+R*u]+[d+R*u*np.exp(2j*np.pi*s) for s in np.linspace(0,1,200)[1:]]+[O.X0]
    for k in range(3):
        L=lasso(k); w0=free_reduce(word(L,r0))
        T1,L1=xpath_transport(xp,T0,L)
        # roots return as a set; read with the base-fibre root positions (labels = positions)
        Bp=L1[0]; closed=[B]+list(L1)+[B]
        w1=free_reduce(word(closed,r0))
        rels.append('(%s)^-1*%s'%(gw(w0),gw(w1)))
print('F:=FreeGroup("g1","g2","g3");; g1:=F.1;; g2:=F.2;; g3:=F.3;;')
print('rels:=[%s];;'%(', '.join(rels)))
