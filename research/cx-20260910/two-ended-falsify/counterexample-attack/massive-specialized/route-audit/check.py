"""Exact controls for two scoped route-audit lemmas; no JC2 conclusion."""
import itertools,json,hashlib
from pathlib import Path
import sympy as s

def main():
    x,y,w,r,t=s.symbols('x y w r t');checks=0
    H=x+y**2;P=H**2+y;Q=H+P**2
    jac=s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x));assert jac==-1;checks+=1
    R,S=s.symbols('R S');h=S-R**2;iy=R-h**2;ix=h-iy**2
    assert s.expand(ix.subs({R:P,S:Q},simultaneous=True))==x
    assert s.expand(iy.subs({R:P,S:Q},simultaneous=True))==y
    assert s.expand(P.subs({x:ix,y:iy},simultaneous=True))==R
    assert s.expand(Q.subs({x:ix,y:iy},simultaneous=True))==S;checks+=4
    A=s.expand(x**4*P.subs(y,w/x));B=s.expand(x**8*Q.subs(y,w/x));f=s.diff(A,w)/4;bw=s.rem(s.diff(B,w),f,w)
    assert s.expand(f-(w**3+x**3*w+x**3/4))==0
    assert bw==2*x**6*w;checks+=2
    V=s.expand(x*s.diff(A,x)-4*A)
    assert s.rem(V*s.diff(B,w)+x**12,f,w)==0;checks+=1
    matrix=s.zeros(3)
    for j in range(3):
        rem=s.Poly(s.rem(bw*w**j,f,w),w)
        for i in range(3):matrix[i,j]=rem.nth(i)
    def order(poly):
        return min(e[0] for e,c in s.Poly(poly,x).terms() if c)
    cumulative=[0]
    for k in range(1,4):
        minors=[s.expand(matrix.extract(rows,cols).det()) for rows in itertools.combinations(range(3),k) for cols in itertools.combinations(range(3),k)]
        cumulative.append(min(order(v) for v in minors if v))
    smith=[cumulative[i+1]-cumulative[i] for i in range(3)]
    assert smith==[6,6,9];assert cumulative[-1]==(8-1)*(s.degree(P.subs(x,0),y)-1)==21;checks+=2
    assert smith!=[7,7,7];checks+=1
    # Fixed-Magnus failure of independently feasible specializations.
    nu6,nu12=s.symbols('nu6 nu12');equation=3*x*x/s.Integer(8)+nu6*x/2+nu12
    assert not s.solve([equation.subs(x,k) for k in (1,2,3)],(nu6,nu12));checks+=1
    z=s.symbols('z');q=s.symbols('q');beta=3;AA=t**18+x
    # Direct formal expansion in D for each pointwise compensating choice.
    power=s.series((1+x*q**6)**s.Rational(3,2),q,0,19).removeO()/q**9
    lower=s.series((1+x*q**6)**s.Rational(-1,2),q,0,7).removeO()*q**3
    negative=s.expand(power-s.Rational(3,8)*x*x*lower)
    assert negative.coeff(q,3)==0 and negative.coeff(q,9)==x**3/8;checks+=2
    # Scaled full-tail degree bound with every permitted Magnus constant.
    n,m,alpha,beta,p,qq,L=4,6,1,2,2,3,1
    U={2:1+x+x*x,3:2-x+x**3,4:3+x*x+x**4};F=1+sum(v*q**j for j,v in U.items())
    eta=s.symbols('eta');nus={h:s.symbols(f'nu{beta*h}') for h in range(1,(m+n-2)//beta+1)}
    for ell in range(1,n):
        G=0
        for h in range((m+n-2)//beta+1):
            index=m-beta*h+ell
            if index<0:continue
            coeff=s.expand(s.series(F**s.Rational(m-beta*h,n),q,0,index+1).removeO()).coeff(q,index)
            G+=(1 if h==0 else nus[h])*x**(L*h)*coeff
        if ell==n-1:G-=eta*x**(L*(p+qq))
        assert s.Poly(s.expand(G),x).degree()<=m+ell;checks+=1
    samples=list(range(1,m+n+1));vandermonde=s.Matrix([[k**j for j in range(m+n)] for k in samples]);assert vandermonde.det()!=0;checks+=1
    insufficient=s.prod(x-k for k in samples[:-1]);assert s.degree(insufficient,x)==m+n-1 and all(insufficient.subs(x,k)==0 for k in samples[:-1]);checks+=1
    result={'status':'PASS','checks':checks,'new_proof_status':'author proofs; independent mathematical review pending','smith_control':{'jacobian':-1,'four_inverse_identities':True,'smith':[6,6,9],'finite_source_sum':21},'shared_parameter_control':'three exact samples inconsistent despite pointwise full-high-tail solutions','interpolation_control':'all allowed Magnus columns retained; scaled degree bounds and exact Vandermonde determinant checked','source_sha256':hashlib.sha256(Path(__file__).with_name('new-lemmas.md').read_bytes()).hexdigest()}
    Path(__file__).with_name('evidence.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
