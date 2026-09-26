"""Exact formal-prefix controls. SymPy; no claim beyond the specified rows."""
import json
import sympy as s
q,w=s.symbols('q w')
A,B,C,H=s.symbols('A B C H')

def coefficient_power(n, target):
    # Generalized-binomial expansion of (U^2+C+H/q^2)^(n/2).
    # Every omitted j has highest q weight below target.
    out=0
    for j in range(max(0,(n-target)//2)+1):
        m=n-2*j
        for h in range(j+1):
            power_U=target+2*h
            t=m-power_U
            if t<0 or (m>=0 and t>m):
                continue
            out += (s.binomial(s.Rational(n,2),j)*s.binomial(j,h)
                    *C**(j-h)*H**h*s.binomial(m,t)*A**power_U*B**t)
    return s.factor(out)

# Arbitrary-n proof is in result.md. These independent finite expansion controls
# stress all H contributions and both negative homogeneous powers.
for n in [1,3,5,9,15]:
    k=(n-1)//2
    beta=s.binomial(s.Rational(n,2),k+1)
    gamma=s.binomial(s.Rational(n,2),k+2)
    assert s.simplify((k+2)*gamma+beta/2)==0
    expected={-1:beta*C**(k+1)/A,
              -2:-B*beta*C**(k+1)/A**2,
              -3:(B**2*beta*C**(k+1)+gamma*C**(k+2))/A**3
                  +H*(k+1)*beta*C**k/A}
    for target,principal in expected.items():
        difference=s.cancel(coefficient_power(n,target)-principal)
        assert not s.denom(difference).has(A,B,C,H)
    for target in range(n+1):
        assert not s.denom(s.cancel(coefficient_power(n,target))).has(A,B,C,H)
assert coefficient_power(-1,-1)==1/A
assert coefficient_power(-1,-2)==-B/A**2
assert coefficient_power(-1,-3)==(2*B**2-C)/(2*A**3)
assert coefficient_power(-2,-2)==1/A**2
assert coefficient_power(-2,-3)==-2*B/A**3
assert coefficient_power(-3,-3)==1/A**3

# Jet calculation, independent of the binomial calculation above.
t,d,a,c,k,l,h,p,ss=s.symbols('t d a c k l h p ss')
V1=p*k
V2=(p*l+ss*k*k)/2
# Numerator of the q^-3 polar fraction after c_-1,c_-2,c_-3 cancellation.
num=s.expand((d+a*t)**2*(V1*t+V2*t*t)-p*k*k*t*t/4
             +(h*p+s.Rational(1,4))*t*t)
assert s.expand(num.coeff(t,1)-d*d*p*k)==0
assert s.expand(4*num.coeff(t,2)-(2*d*d*(p*l+ss*k*k)
                    +8*a*d*p*k+p*(4*h-k*k)+1))==0

# Exact no-go and survival controls for the stated jet strata.
jet=2*d*d*(p*l+ss*k*k)+p*(4*h-k*k)+1
assert s.simplify(jet.subs({d:0,h:k*k/4}))==1
assert s.simplify(jet.subs({k:0,l:-2*h/d**2}))==1
assert s.simplify(jet.subs({p:0,ss:-1/(2*d*d*k*k)}))==0

# Concrete positive prefix: lambda=b=1,a=0,v=2,C=w.
Av=w-2; Hv=w**3*(w-1); U=q*Av+1
F=Hv/q**2+U**2+w
coeffs={3:-s.Rational(2,3)*Av**3,2:-2*Av**2,1:-w*Av,
        0:s.Rational(4,3)-w,-1:-Av*(Hv+s.Rational(1,4)),
        -2:-Hv+s.Rational(1,4),-3:-Hv/2+s.Rational(1,24)}
G=sum(g*q**j for j,g in coeffs.items())
bracket=s.expand(q*q*(s.diff(F,q)*s.diff(G,w)-s.diff(F,w)*s.diff(G,q)))
assert bracket.coeff(q,0)==1
for j in range(1,7): assert bracket.coeff(q,j)==0
assert s.expand(bracket-1)!=0  # finite prefix is not a mate
assert coeffs[-1].subs(w,0)!=0  # fails required native endpoint divisibility

# Reconstruct same coefficients independently from the formal square root.
terms={3:-s.Rational(2,3),1:2,-1:-1,-3:-s.Rational(1,3)}
for target,g in coeffs.items():
    expr=sum(weight*coefficient_power(n,target) for n,weight in terms.items())
    expr=expr.subs({A:Av,B:1,C:w,H:Hv})
    if target==-3: expr+=1/(4*Av)
    assert s.cancel(expr-g)==0
# Omit c_-1: exact nonzero q^-1 residue reappears.
assert s.limit((coefficient_power(1,-1)*2-coefficient_power(3,-1)*s.Rational(2,3))
               .subs({A:Av,B:1,C:w,H:Hv})*Av,w,2)==1
# Mutate the particular sign: the source row changes from +1 to -1.
wrong=G-q**-3/(2*Av)
wrong_bracket=s.expand(q*q*(s.diff(F,q)*s.diff(wrong,w)-s.diff(F,w)*s.diff(wrong,q)))
assert s.simplify(s.limit(wrong_bracket,q,s.oo))==-1
print(json.dumps({'odd_power_controls':[1,3,5,9,15],
 'negative_power_and_jet_identities':'PASS',
 'polynomial_prefix_through_source_row':'PASS',
 'prefix_not_a_mate_and_not_native':'PASS',
 'omitted_negative_power_and_sign_mutations':'DETECTED'},indent=2))
