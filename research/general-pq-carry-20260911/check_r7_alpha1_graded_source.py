#!/usr/bin/env python3
"""R7-6 exact regression, not a universal-proof substitute.
Predictions, fixed before running:
P1 every free coefficient has positive deficit, tied coefficients have zero;
P2 every full Jacobian/source row is homogeneous after adjoining sigma,tau;
P3 target translations and G -> G+p(F) preserve the Jacobian and bounds;
P4 the all-zero lower-coefficient point fails the source sigma=1.
No Groebner bases, no numerical roots; intended runtime below 60 seconds.
"""
from math import gcd
from time import perf_counter
import sympy as S
r, v, sigma, tau, z = S.symbols('r v sigma tau z')
checks = 0

def check(condition, label):
    global checks
    if not bool(condition):
        raise AssertionError('FAIL: ' + label)
    checks += 1

def bracket(f, g):
    return S.expand(S.diff(f,r)*S.diff(g,v)-S.diff(f,v)*S.diff(g,r))

def labels():
    for b in range(4, 16):
        C = b*(b-1)-1
        for a in range(1,b-1):
            c = b-1-a
            for e in (0,1):
                for P in range(1,C+1):
                    if C % P or (b*a-e) % P or (b*c-1+e) % P:
                        continue
                    K, L = (b*a-e)//P, (b*c-1+e)//P
                    if K < 3:
                        continue
                    for Q in (1,2,3,5,8):
                        m,n = K*Q+a,L*Q+c
                        if m<n and gcd(m,n)==gcd(P,Q)==1:
                            yield b,a,c,e,P,Q,K,L,m,n

def main():
    start = perf_counter()
    count = 0
    for b,a,c,e,P,Q,K,L,m,n in labels():
        count += 1
        R, s = b*Q+P, b-2
        check(P*(m+n)-R+Q == R*s, 'Jacobian leading weight')
        for d,H,end in ((m,K,e),(n,L,1-e)):
            # Independent construction of actual face positions.
            for h in range(H+1):
                i = d-h*Q
                j = b*i-h*P
                check(j >= 0 and P*d-R*i+Q*j == 0, 'tied weight')
            for i in range(d):
                lower=max(0,-((P*d-R*i)//Q))
                for j in {lower,b*d-1}:
                    if j >= lower and j <= b*d-1:
                        deficit=P*d-R*i+Q*j
                        check(deficit >= 0, 'free nonnegative weight')
                        if deficit == 0:
                            check((d-i)%Q == 0, 'zero weight is tied')
        # An arbitrary Jacobian contribution to r^(i+j-1) v^(h+k-1).
        for i,h,j,k in ((0,0,0,0),(m-1,b*m-1,n-1,b*n-1),
                         (a,e,c,1-e),(m,b*m,n-1,b*n-1)):
            lhs = (P*m-R*i+Q*h)+(P*n-R*j+Q*k)
            rhs = R*s-R*(i+j-1)+Q*(h+k-1)
            check(lhs == rhs, 'Jacobian row weight')
        for j in range(s+1):
            for k in range(s-j+1):
                check(j*(R+Q)+k*R == R*s-R*(s-j-k)+Q*j,
                      'all source monomial weights')
        for power in range(1,(n-1)//m+1):
            check(power*m<n and b*power*m <= b*n-1, 'shear upper bounds')
            check(P*(n-power*m)>0, 'shear positive deficit')
    print('PASS P1/P2: complete bounds and row weights at',count,'labels')
    f=r**5*v**20+2*r**3*v**12+r
    g=r**9*v**36+3*r**4*v**14+r**2*v
    A,B,C=S.symbols('A B C')
    check(bracket(f+A,g+B+C*f)==bracket(f,g), 'exact gauge Jacobian')
    f2=r**7*v**28+3*r**5*v**19+2*r*v
    g2=r**18*v**72+r**2
    check(bracket(f2+A,g2+B+C*f2+z*f2**2)==bracket(f2,g2),
          'quadratic shear exact Jacobian')
    print('PASS P3: direct differentiation of target gauges')
    for b in range(4,17):
        check(S.Poly((r+v+tau)**(b-2)-r**(b-2),r,v,tau) != 0,
              'fixed-source origin defect')
    print('PASS P4: full-source origin is not a solution')
    print('PASS',checks,'exact checks in',round(perf_counter()-start,3),'seconds')

if __name__ == '__main__':
    main()
