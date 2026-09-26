import sympy as S
s,t,z,u,c,v,kap=S.symbols('s t z u c v kappa')

def J(P,Q):
    return S.factor(S.diff(P,s)*S.diff(Q,t)-S.diff(P,t)*S.diff(Q,s))

def part(P,p,m):
    A=S.Poly(P,t).LC()
    H=S.expand(P.subs(t,1/z)*z**p/A-1)
    terms=sum(S.binomial(S.Rational(m,p),r)*H**r for r in range(m+1))
    terms=S.Poly(S.expand(terms),z)
    return S.expand(A**S.Rational(m,p)*sum(terms.nth(i)*t**(m-i) for i in range(m+1)))

# Independent positive oracle: known polynomial automorphism, plus a target shear.
P=s+t**2
U=part(P,2,1); V=part(P,2,3)
assert U==t and S.expand(V-t**3-S.Rational(3,2)*s*t)==0
assert J(P,U)==1 and J(P,V)==S.Rational(3,2)*s
Q=t+P**2
assert J(P,Q)==1 and S.expand(Q-U-part(P,2,4))==0
# Mutant: dropping the fractional-power column loses the known mate.
assert J(P,P)==0 and J(P,1)==0 and J(P,U)!=0
print('positive automorphism/shear and missing-column mutant: PASS')

# Independent negative oracle: all inverse coefficient differentials are exact,
# but a polynomial mate is impossible since both P derivatives vanish at t=0.
# Full rational kappa control has the required strict w=2d leading profile.
for d in (4,5,7):
    R=s**(d+1)*(s-1)**(d-1)
    H=d*s*(s-1)
    P=R**2*t**(2*d); U=R*t**d
    Q=U**3+1/(2*U)-kap*H/(2*d*R**2*t**(2*d-1))
    assert J(P,Q)==kap
    W=S.expand(Q**2-P**3)
    assert S.simplify(S.limit(W/t**(2*d),t,S.oo)-R**2)==0
    assert S.simplify(S.limit((W-R**2*t**(2*d))/t**(d+1),t,S.oo)+kap*R*s*(s-1))==0
    assert S.diff(P,s).subs(t,0)==S.diff(P,t).subs(t,0)==0
    # Same-source P belongs to I by direct chart substitution, all rows at once.
    chart=S.factor(P.subs({s:1/u,t:u**3*c-u**2}, simultaneous=True))
    assert S.Poly(chart,u,c) is not None
    assert S.simplify(chart-(1-u)**(2*d-2)*(u*c-1)**(2*d))==0
    # Rational Q fails endpoint t=0 with a forced nonzero leading polar term.
    assert S.simplify(S.limit(Q*t**(2*d-1),t,0)+kap*H/(2*d*R**2))==0
    # T=s^2 v^(d-1), s=(1-v^d)^-1; inverse t has only xi^-1.
    sv=1/(1-v**d); Tv=sv**2*v**(d-1)
    assert S.simplify(S.diff(sv,v)/Tv-d)==0
    assert S.simplify(S.diff(d*v,v)-S.diff(sv,v)/Tv)==0
    assert J(P,Q+kap*t)!=kap
    print(f'd={d}: exact J, residual/forcing, full P membership, endpoint pole, mutant: PASS')

# Exact all-d factor identity, checked independently without fractional powers.
X,Y,ax,bx,cx=S.symbols('X Y a b c0')
pform=X**2+Y
qform=X**3+S.Rational(3,2)*X*Y+ax*pform+bx*X+cx
jacXY=S.expand(S.diff(pform,X)*S.diff(qform,Y)-S.diff(pform,Y)*S.diff(qform,X))
assert S.expand(jacXY+S.Rational(3,2)*Y+bx)==0
assert S.expand(X**3-(3*pform+2*bx)*X+2*(qform-ax*pform-cx))==0
assert S.expand(X**3-(2*pform+2*bx)*X+2*(qform-ax*pform-cx))!=0
print('universal approximate-square factor via independent chain rule: PASS')

# All source-membership rows and three large-delay profiles at once.
for d in (4,5,7):
    R=s**(d+1)*(s-1)**(d-1)
    U=R*t**d; H=s**3*t+s; P=U**2+H
    V=U**3+S.Rational(3,2)*U*H
    assert J(P,V)==S.factor(S.Rational(3,2)*H*J(H,U))
    Ui=(1-u)**(d-1)*(u*c-1)**d
    assert S.factor(U.subs({s:1/u,t:u**3*c-u**2}, simultaneous=True)-Ui)==0
    assert S.factor(H.subs({s:1/u,t:u**3*c-u**2}, simultaneous=True))==c
    for a,b,c0,w in ((1,0,0,5*d),(0,1,0,4*d),(0,0,1,3*d)):
        Q=V+a*P+b*U+c0
        assert J(P,Q)==S.factor((S.Rational(3,2)*H+b)*J(H,U))
        W=S.Poly(S.expand(Q**2-P**3),t)
        assert W.degree()==w
        assert S.Poly(Ui**3+S.Rational(3,2)*Ui*c+a*(Ui**2+c)+b*Ui+c0,u,c) is not None
        assert J(P,Q)!=0 and J(P,Q)!=kap
    print(f'd={d}: full-member polynomial controls w=3d,4d,5d rejected by factor: PASS')

# A nonzero return term: direct binomial expansion, independently of division.
Ut=t**4+1; Ht=s*t**3; Pt=Ut**2+Ht
Az=S.expand(Pt.subs(t,1/z)*z**8-1)
term=S.Integer(1); expansion=S.Integer(1)
for n in range(1,4):
    term=S.Poly(S.expand(term*Az),z)
    term=S.Add(*(term.nth(i)*z**i for i in range(13)))
    expansion+=S.binomial(S.Rational(3,2),n)*term
expansion=S.Poly(S.expand(expansion),z)
Vdirect=S.expand(sum(expansion.nth(i)*t**(12-i) for i in range(13)))
Cret=S.div(Ht**2,Ut,t)[0]
assert Cret==s**2*t**2
Vreturn=Ut**3+S.Rational(3,2)*Ut*Ht+S.Rational(3,8)*Cret
assert S.expand(Vdirect-Vreturn)==0
assert J(Pt,Vdirect)==S.factor(S.Rational(3,2)*Ht*J(Ht,Ut)+S.Rational(3,8)*J(Pt,Cret))
assert S.expand(Vdirect-(Ut**3+S.Rational(3,2)*Ut*Ht))!=0
print('nonzero return quotient, direct binomial oracle, omitted-return mutant: PASS')
