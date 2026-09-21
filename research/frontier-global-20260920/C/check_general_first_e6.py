import sympy as s

w,z,t,tau,eps=s.symbols('w z t tau eps')

def Q(j):
    return sum((j-1-k)*w**k for k in range(j-1))

for m in range(5,13):
    A,B=Q(m),Q(m+1)
    assert s.expand((w-1)**2*A-(w**m-m*w+m-1))==0
    assert s.gcd(A,s.diff(A,w))==1
    assert s.gcd(B,s.diff(B,w))==1
    assert s.gcd(A,B)==1
    R=-A/B
    assert s.cancel(R.subs(w,1))==-s.Rational(m-1,m+1)
    assert s.cancel(s.diff(R,w).subs(w,1))==s.Rational(m-1,3*(m+1))
    critical=s.expand(s.diff(A,w)*B-A*s.diff(B,w))
    assert s.degree(critical,w)==2*(m-1)-2
    assert s.gcd(critical,A*B)==1
    # Infinity is a simple zero: R(1/u)=-u+O(u^2).
    u=s.symbols('u')
    assert s.limit(R.subs(w,1/u)/u,u,0)==-1
    print(f'm={m}: rational degree {m-1}; zero/pole fibres regular; '
          f'critical degree {2*m-4}; marked derivative exact')

for m in range(5,11):
    old=z**m+sum((j+1)*z**j for j in range(4,m))
    new=old+eps*z**(m+1)
    numerator=s.expand(new-new.subs(z,t)-s.diff(new,z).subs(z,t)*(z-t))
    q,remainder=s.div(numerator,(z-t)**2,z)
    assert remainder==0
    scaled=s.cancel(q.subs(z,t*w)/t**(m-2)).subs(t,tau/eps)
    expected=Q(m)+tau*Q(m+1)+sum(
        (j+1)*(eps/tau)**(m-j)*Q(j) for j in range(4,m))
    assert s.cancel(scaled-expected)==0
print('Exact far-root scaling identity PASS for degree raising 5->6 through 10->11.')

alpha,beta,v=s.symbols('alpha beta v')
Y=u**4+alpha*u**5+beta*u**6
normalized=s.expand(Y.subs(u,v-alpha*v**2/4))
assert normalized.coeff(v,4)==1 and normalized.coeff(v,5)==0
mutated=s.expand(Y.subs(u,v-alpha*v**2/3))
assert mutated.coeff(v,5)==-alpha/3
print('E6 shear coefficient check PASS; wrong coefficient 1/3 rejected.')

# Recheck the rank calculation used in the coefficient-stratum argument.
r,F0,F1=s.symbols('r F0 F1', nonzero=True)
q0=-F0/r
q1=s.expand((q0-F1)/r)
q2=q1/r
q3=q2/r
assert s.cancel(q2+(F0+r*F1)/r**3)==0
assert s.cancel(q3+(F0+r*F1)/r**4)==0
print('Root-stratum coefficient tangent formula PASS.')
print('These exact controls do not replace the topology proof.')
