"""Bounded exact oracles for the all-row linear reduction; no existence search."""
import sympy as S

s, t, u, c = S.symbols('s t u c')
chart = s + s**3*t


def basis(N):
    ans = []
    for j in range(N+1):
        for r in range(3*j+1):
            a, b = divmod(r, 3)
            ans.append(S.expand(chart**a*s**b*t**(j-a)))
    return ans


def jac(P, Q):
    return S.expand(S.diff(P,s)*S.diff(Q,t)-S.diff(P,t)*S.diff(Q,s))


def wr(P, Q, h=2, k=3):
    return S.expand(h*P*S.diff(Q,t)-k*Q*S.diff(P,t))


def member(F):
    # Independent literal substitution; this does not inspect the basis code.
    image = S.expand(F.subs({s:1/u, t:u**3*c-u**2}, simultaneous=True))
    return all(term.as_powers_dict().get(u,0) >= 0
               for term in S.Add.make_args(image))


def high_matrix(P, q):
    images = [S.Poly(wr(P,f),s,t).as_dict() for f in basis(q-1)]
    rows = sorted(set().union(*(set(m for m in d if m[1]>=2)
                               for d in images)))
    return S.Matrix([[d.get(m,0) for d in images] for m in rows])


def decompose(F, N):
    # Leading-coefficient subtraction, independent of solving the matrix.
    remainder = S.expand(F)
    coeffs = {}
    for j in range(N,-1,-1):
        lead = S.Poly(remainder,t).nth(j)
        for (r,), val in S.Poly(lead,s).terms():
            if val == 0:
                continue
            assert r <= 3*j
            a,b = divmod(r,3)
            remainder = S.expand(remainder-val*chart**a*s**b*t**(j-a))
            coeffs[j,r] = val
    assert remainder == 0
    return coeffs


def run():
    h,k,d,p,q,D,w = 2,3,2,4,6,8,4
    X = s**3*t**2
    for theta in (0,1,2):
        P = X**2+theta
        Q = X**3+S.Rational(3,2)*theta*X
        W = S.expand(Q**h-P**k)
        U = wr(P,Q)
        assert W == -S.Rational(3,4)*theta**2*X**2-theta**3
        assert U == 6*theta**2*s**3*t
        assert jac(P,Q) == 0
        assert member(P) and member(Q)
        G0 = S.Poly(W,t).nth(w)
        assert S.expand(s**9*S.Poly(U,t).nth(1)+D*s**6*G0) == 0
        M = high_matrix(P,q)
        assert M.cols == q*(3*q-1)//2 == 51
        assert M.rank() == 51
        decompose(Q,q)
        print(f'theta={theta}: all power/membership identities; rank 51; kappa=0')
    assert all(member(f) for f in basis(q))
    assert len(basis(q)) == (q+1)*(3*q+2)//2 == 70
    print('All 70 basis elements independently pass literal chart membership')

    P = X**2+1
    Q = X**3+S.Rational(3,2)*X
    mutated = Q+1
    assert member(mutated) and jac(P,mutated) == 0
    assert S.degree(wr(P,mutated),t) > 1
    assert S.degree(S.expand(mutated**h-P**k),t) > w
    print('Mutation Q+1: membership/J unchanged; full power-support test rejects')

    # Outside I: a positive nonconstant-J control for the algebraic degree lemma.
    P2 = t**4+s
    Q2 = t**6+S.Rational(3,2)*s*t**2
    W2 = S.expand(Q2**2-P2**3)
    assert S.degree(W2,t) == 4
    assert wr(P2,Q2) == 6*s**2*t
    assert jac(P2,Q2) == 3*s*t
    assert S.Poly(jac(P2,Q2),t).nth(0) == 0
    assert S.Poly(jac(P2,Q2),t).nth(1) != 0
    assert not member(P2)
    print('Endpoint oracle outside I: exact power support but nonzero t-J row detected')

    # Deliberately violate the constant leading-ratio hypothesis, retaining I.
    P3,Q3 = t**4,s*t**6
    assert member(P3) and member(Q3) and wr(P3,Q3) == 0
    assert jac(P3,Q3) == -4*t**9
    assert S.degree(Q3**2-P3**3,t) == 12
    print('Nonconstant leading-ratio mutation: U alone is insufficient; hypothesis retained')

    # The injectivity hypothesis p>=3 is sharp: at p=2 a constant is invisible.
    assert wr(t**2, S.Integer(1)) == -6*t
    print('p=2 exception retained: constant variation has no high Wronskian coefficient')
    print('PASS exact finite oracles; no universal exclusion or nonzero-J carrier claimed')


if __name__ == '__main__':
    run()
