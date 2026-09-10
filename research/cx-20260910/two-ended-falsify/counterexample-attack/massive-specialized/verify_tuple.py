"""Exact full Laurent-tail and original Q-descent verifier for fixed integer P.

No approximate or numerical acceptance. Sparse Laurent arithmetic is rational.
This expensive escalation is intended only for exact specialized survivors.
An exact plane Keller pair is emitted as a candidate, never as a counterexample.
"""
import argparse,json,signal
from fractions import Fraction as Q
HS=(1,2,4,5,6,7,8,10,11,12,13,14)
def add(a,b,scale=Q(1)):
    out=a.copy()
    for k,v in b.items():
        out[k]=out.get(k,Q(0))+scale*v
        if not out[k]:del out[k]
    return out
def mul(a,b):
    out={}
    for i,x in a.items():
        for j,y in b.items():out[i+j]=out.get(i+j,Q(0))+x*y
    return {i:v for i,v in out.items() if v}
def power_series(f,exponent,K):
    out=[{0:Q(1)}]+[{} for _ in range(K)]
    nz=[(j,v) for j,v in enumerate(f) if j and v]
    for k in range(1,K+1):
        value={}
        for j,v in nz:
            if j<=k:value=add(value,mul(v,out[k-j]),((exponent+1)*j-k)/k)
        out[k]=value
    return out
def make_f(alpha,beta,a,b,c):
    n=6*beta;L=beta-alpha
    root=[{} for _ in range(beta+1)];root[0]={0:Q(1)};root[alpha]={-alpha*L:Q(b)};root[beta]={alpha*beta:Q(a)}
    f=[{0:Q(1)}]
    for _ in range(6):
        g=[{} for _ in range(len(f)+beta)]
        for i,v in enumerate(f):
            for j,w in enumerate(root):
                if v and w:g[i+j]=add(g[i+j],mul(v,w))
        f=g
    for r in range(6):f[r+2]=add(f[r+2],{2*alpha-beta-r*L:Q(c[r])})
    for r in range(4):f[n]=add(f[n],{beta*(r+1):Q(c[6+r])})
    f[n-1]=add(f[n-1],{-alpha:Q(c[10]),L:Q(c[11])})
    return f

def affine_solution(rows,count,eta_index):
    basis={}
    for original in rows:
        row=original[:]
        for pivot,b in sorted(basis.items()):
            q=row[pivot]
            if q:row=[v-q*w for v,w in zip(row,b)]
        pivot=next((i for i,v in enumerate(row) if v),None)
        if pivot is None:continue
        if pivot==count:return None,'inconsistent'
        value=row[pivot];basis[pivot]=[v/value for v in row]
    free=[i for i in range(count) if i not in basis]
    def choose(free_index=None):
        sol=[Q(0)]*count
        if free_index is not None:sol[free_index]=Q(1)
        for pivot,b in sorted(basis.items(),reverse=True):sol[pivot]=-b[-1]-sum(b[j]*sol[j] for j in range(pivot+1,count))
        return sol
    sol=choose()
    if not sol[eta_index]:
        for free_index in free:
            sol=choose(free_index)
            if sol[eta_index]:break
    if not sol[eta_index]:return None,'eta_forced_zero'
    return sol,'nonzero_eta_solution'

def pmul(a,b):
    out={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():out[i+k,j+l]=out.get((i+k,j+l),Q(0))+v*w
    return {e:v for e,v in out.items() if v}
def deriv(poly,axis):
    out={}
    for e,v in poly.items():
        if e[axis]:
            f=list(e);f[axis]-=1;out[tuple(f)]=e[axis]*v
    return out
def original_p(alpha,beta,a,b,c):
    root={(alpha,beta):Q(1),(alpha,0):Q(a),(0,beta-alpha):Q(b)};p={(0,0):Q(1)}
    for _ in range(6):p=pmul(p,root)
    for r in range(6):p=add(p,{(6*alpha-r-1,6*beta-r-2):Q(c[r])})
    for r in range(4):p=add(p,{(r+1,0):Q(c[6+r])})
    return add(add(p,{(0,1):Q(c[10])}),{(1,1):Q(c[11])})
def encode(poly):return [[i,j,str(v)] for (i,j),v in sorted(poly.items())]
def verify(alpha,beta,a,b,c):
    n=6*beta;m=9*beta;L=beta-alpha;f=make_f(alpha,beta,a,b,c)
    # Columns: twelve effective nu, eta, fixed nu0. All omitted nu are
    # polynomial target shears and cannot change tail/descent/Jacobian validity.
    equations={};bcols=[]
    for column,h in enumerate((*HS,0)):
        actual_column=column if h else 13
        degree=m-beta*h;values=power_series(f,Q(9-h,6),degree+n-1)
        bpoly={}
        for k,value in enumerate(values):
            tdegree=degree-k
            if tdegree>=0:
                for zpower,v in value.items():
                    bpoly[zpower,tdegree]=v
                    if (zpower+alpha*tdegree)%beta or zpower+alpha*tdegree<0:
                        row=equations.setdefault(('descent',zpower,tdegree),[Q(0)]*14);row[actual_column]+=v
            elif 1<=-tdegree<=n-1:
                for zpower,v in value.items():
                    row=equations.setdefault(('tail',-tdegree,zpower),[Q(0)]*14);row[actual_column]+=v
        bcols.append(bpoly)
    equations.setdefault(('tail',n-1,L),[Q(0)]*14)[12]=-1
    solution,reason=affine_solution(equations.values(),13,12)
    if solution is None:return {'status':'EXACT_TUPLE_EXCLUDED','reason':reason,'equations':len(equations)}
    # Independently verify every original linear coefficient equation.
    assert all(sum(v*s for v,s in zip(row[:-1],solution))+row[-1]==0 for row in equations.values())
    bpoly={}
    for column,poly in enumerate(bcols):bpoly=add(bpoly,poly,solution[column] if column<12 else Q(1))
    qpoly={}
    for (r,j),v in bpoly.items():
        assert (r+alpha*j)%beta==0 and r+alpha*j>=0
        qpoly[(r+alpha*j)//beta,j]=v
    ppoly=original_p(alpha,beta,a,b,c)
    jac=add(pmul(deriv(ppoly,0),deriv(qpoly,1)),pmul(deriv(ppoly,1),deriv(qpoly,0)),Q(-1))
    assert len(jac)==1 and (0,0) in jac and jac[0,0]
    assert jac[0,0]==6*L*solution[12]
    return {'status':'EXACT_PLANE_KELLER_CANDIDATE','P':encode(ppoly),'Q':encode(qpoly),'jacobian':str(jac[0,0]),'eta':str(solution[12]),'nu':{str(beta*h):str(solution[i]) for i,h in enumerate(HS)},'endpoint_symbols':{'zero':f'(T^{beta}+({b})T^{L})^6, ninth power for B','infinity':f'(T^{beta}+({a}))^6, ninth power for B'},'not_a_counterexample_yet':'Requires polynomial inverse verification or rigorous noninvertibility certificate; order d,e and source normalization diagnostics remain pending.'}
def main():
    ap=argparse.ArgumentParser()
    for key in ('alpha','beta','a','b'):ap.add_argument(key,type=int)
    ap.add_argument('coefficients',help='JSON array of twelve integers');ap.add_argument('--seconds',type=int,default=60)
    args=ap.parse_args();c=json.loads(args.coefficients)
    if len(c)!=12 or any(not isinstance(v,int) for v in c):raise ValueError('twelve integer coefficients required')
    def deadline(*_):raise TimeoutError('full symbolic compiler deadline')
    signal.signal(signal.SIGALRM,deadline);signal.alarm(args.seconds)
    try:out=verify(args.alpha,args.beta,args.a,args.b,c)
    except TimeoutError:out={'status':'UNRESOLVED_TIMEOUT','stage':'full_symbolic_tail_and_descent'}
    print(json.dumps(out),flush=True)
if __name__=='__main__':main()
