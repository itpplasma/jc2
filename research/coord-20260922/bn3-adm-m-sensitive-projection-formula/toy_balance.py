# Lattice-level no-go model: one extra sheet pair (E2^(4)->E'_6, E2->E'_7), both over a free point of
# D_(-1,-2) (the other root direction), b=2, a=1,2. Check the three projection identities
#   <F*Z6,F*Z6> = d a(E'6)=0, <F*Z6,F*Z7> = d <Z6,Z7>, <F*Z7,F*Z7> = d a(E'7) = -d, d=2 (o=f=1),
# with c_M=0, for m=1,2,3. Route 1: exact inverse of the joint source lattice. Route 2: tree formula.
import sympy as sp
exec(open('lattice.py').read().split('out=[]')[0])
rays=[(1,0),(0,1),(-1,1),(-1,0),(-1,-1),(-1,-2),(0,-1)]
Mt=None
for m in (1,2,3):
    rays=[(1,0),(0,1)]+[(-j,j+1) for j in range(1,m+1)]+[(-1,1),(-1,0),(-1,-1),(-1,-2),(0,-1)]
    names,M=model(rays,list(range(2,len(rays))))
    names,M=blow_free(names,M,str((-m,m+1)),'E'); names,M=blow_free(names,M,'E','M')
    prev='(-1, -2)'
    for k in range(1,6): names,M=blow_free(names,M,prev,'F%d'%k); prev='F%d'%k
    Mi=M.inv(); G=lambda a,b: Mi[names.index(a),names.index(b)]
    D0=str((-m,m+1)); assert abs(M.det())==1
    A66=G(D0,D0)+2*G(D0,'F4')+G('F4','F4'); A67=G(D0,'E')+G(D0,'F5')+G('F4','E')+G('F4','F5')
    A77=G('E','E')+2*G('E','F5')+G('F5','F5')
    print('m=%d  a(F4)=%s a(F5)=%s  <E,F5>=%s  LHS66=%s (need 0)  LHS67=%s (need 2*<Z6,Z7>=0)  LHS77=%s (need -2)'
          %(m,G('F4','F4'),G('F5','F5'),G('E','F5'),A66,A67,A77),
          ' route2:',-(m-1)*(m-2),-(m-1)*(m-2),-(m*m+m+1)+4*m-3)
