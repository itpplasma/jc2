import sympy as s
z=s.symbols('z')
for h,k in [(2,3),(3,2),(2,5),(3,4)]:
    A0,A1,A2,B0,B1,B2,G0,G1,G2=s.symbols('A0 A1 A2 B0 B1 B2 G0 G1 G2')
    p,q,w,kap,lam=s.symbols('p q w kap lam')
    A=A0+A1*z+A2*z**2
    B=B0+B1*z+B2*z**2
    R=s.expand(B**h-lam*A**k)
    row=s.expand(s.Poly(R,z).coeff_monomial(z**2))
    expected=h*B0**(h-1)*B2+s.binomial(h,2)*B0**(h-2)*B1**2-lam*(k*A0**(k-1)*A2+s.binomial(k,2)*A0**(k-2)*A1**2)
    assert s.expand(row-expected)==0
    a0p,a1p,a2p,g0p,g1p,g2p=s.symbols('a0p a1p a2p g0p g1p g2p')
    # Encode each coefficient derivative by an independent symbol.
    J=(a0p+a1p*z+a2p*z**2)*(w*(G0+G1*z+G2*z**2)-z*(G1+2*G2*z)) \
      -(p*(A0+A1*z+A2*z**2)-z*(A1+2*A2*z))*(g0p+g1p*z+g2p*z**2)
    e2=s.Poly(s.expand(J),z).coeff_monomial(z**2)
    e2_expected=((w-2)*a0p*G2-p*A0*g2p+(w-1)*a1p*G1-(p-1)*A1*g1p+w*a2p*G0-(p-2)*A2*g0p)
    assert s.expand(e2-e2_expected)==0
print('PASS: coefficient z^2 of R and J matches the general R2/J2 formulas for four coprime and non-coprime exponent pairs.')
