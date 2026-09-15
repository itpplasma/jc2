"""Exact predictions, recorded before this checker was run.

For the explicit b=8 profiles below over F_103, at EVERY non-5-divisible
coefficient weight <=3D the bounded linearized kernel is zero, except a
one-dimensional kernel at E=7Q+5. Its normalized Hamiltonian vector has
coefficient 1 at r*v^0 in delta F and satisfies the entire linearized
Jacobian. Source weights D,2D permit only sigma,sigma^2; weight 3D permits
sigma^3 and eta times a polynomial of weight 20Q+10 in 5-divisible variables.
These are finite regressions, not proofs for arbitrary Q or characteristic.
The note's characteristic-zero arguments carry those quantifiers.
No Groebner bases. Run with python3, not python3 -O (assertions are tests).
"""
from collections import defaultdict
from math import gcd
from time import perf_counter

PRIME = 103
PROFILES = {1: [1, 1, 46, 9], 3: [1, 1, 41, 4], 4: [1, 1, 90, 46]}

def inverse(value): return pow(int(value) % PRIME, -1, PRIME)
def add(*polynomials):
    result = defaultdict(int)
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items(): result[monomial] = (result[monomial] + coefficient) % PRIME
    return {m: c for m, c in result.items() if c}
def scale(polynomial, scalar): return {m: c * scalar % PRIME for m, c in polynomial.items() if c * scalar % PRIME}
def multiply(left, right):
    result = defaultdict(int)
    for (i, j), a in left.items():
        for (k, ell), b in right.items(): result[i + k, j + ell] = (result[i + k, j + ell] + a * b) % PRIME
    return {m: c for m, c in result.items() if c}
def derivative(polynomial, variable):
    result = {}
    for (i, j), coefficient in polynomial.items():
        exponent = i if variable == 0 else j; value = coefficient * exponent % PRIME
        if value: result[i - (variable == 0), j - (variable == 1)] = value
    return result
def jacobian(left, right): return add(multiply(derivative(left, 0), derivative(right, 1)), scale(multiply(derivative(left, 1), derivative(right, 0)), -1))
def binomial_power(coefficients, exponent, order):
    result = [0] * (order + 1); power = [1] + [0] * order; choose = 1
    for k in range(order + 1):
        for j in range(order + 1): result[j] = (result[j] + choose * power[j]) % PRIME
        power = [sum(power[j - i] * coefficients[i] for i in range(1, min(j, len(coefficients) - 1) + 1)) % PRIME for j in range(order + 1)]
        choose = choose * (exponent - k) * inverse(k + 1) % PRIME
    return result
def matrix_rank(columns):
    if not columns: return 0
    rows = sorted(set().union(*(set(c) for c in columns))); matrix = [[column.get(row, 0) for column in columns] for row in rows]; rank = 0
    for column in range(len(columns)):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][column]), None)
        if pivot is None: continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]; scalar = inverse(matrix[rank][column]); matrix[rank] = [x * scalar % PRIME for x in matrix[rank]]
        for i in range(rank + 1, len(matrix)):
            scalar = matrix[i][column]
            if scalar: matrix[i] = [(x - scalar * y) % PRIME for x, y in zip(matrix[i], matrix[rank])]
        rank += 1
    return rank
def check_profile(q, coefficients):
    m, n, r_weight = 3*q+2, 8*q+5, 8*q+5; beta = binomial_power(coefficients, n * inverse(m) % PRIME, 11)
    assert beta[9] == beta[10] == 0 and coefficients[3] * beta[8] * beta[11] % PRIME != 0
    f = {(m-h*q,8*m-h*r_weight):x for h,x in enumerate(coefficients) if x}; g = {(n-h*q,8*n-h*r_weight):x for h,x in enumerate(beta[:9]) if x}; source=jacobian(f,g)
    assert len(source)==1 and (6,0) in source; return m,n,f,g,source[6,0]
def check_bounded_kernels(q, coefficients):
    m,n,f,g,chi=check_profile(q,coefficients); r_weight,d,exceptional=8*q+5,9*q+5,7*q+5; columns=defaultdict(list); basis=defaultdict(set)
    for side,degree in (("F",m),("G",n)):
        for i in range(degree):
            lower=max(0,(r_weight*i-5*degree+q-1)//q)
            for j in range(lower,8*degree):
                w=5*degree-r_weight*i+q*j
                if 0<w<=3*d:
                    monomial={(i,j):1}; column=jacobian(monomial,g) if side=="F" else jacobian(f,monomial); columns[w].append(column); basis[w].add((side,i,j))
    count=0
    for w in range(1,3*d+1):
        if w%5==0: continue
        nullity=len(columns[w])-matrix_rank(columns[w]); assert nullity==int(w==exceptional),(q,w,nullity); count+=1
    hamiltonian={(6,0):1}; z_raw=[]
    for face in (f,g):
        bracket=jacobian(face,hamiltonian); z_raw.append({(i-6,j):c*inverse(chi)%PRIME for (i,j),c in bracket.items()})
    assert add(jacobian(z_raw[0],g),jacobian(f,z_raw[1]))=={}
    normalization=-chi*inverse(6*coefficients[3])%PRIME; z_f,z_g=[scale(z,normalization) for z in z_raw]
    assert z_f.get((1,0))==1 and all(i>=0 and j>=0 for i,j in z_f) and all(i>=0 and j>=0 for i,j in z_g)
    assert all((side,i,j) in basis[exceptional] for side,z in (("F",z_f),("G",z_g)) for i,j in z)
    assert any((i,j)!=(0,0) for i,j in z_f) and (5*m)//r_weight==1
    print(f"PASS: Q={q}, {count} full non-5-divisible kernel blocks; unique nongauge weight E={exceptional}; eta normalization")
def check_source_weight_semigroup():
    for q in range(1,201):
        if gcd(q,5)!=1: continue
        e,d=7*q+5,9*q+5; assert e<d<2*e and 1<(15*q+10)/(8*q+5)<2
        for k in (1,2,3):
            actual=set()
            for eta_power in range(k*d//e+1):
                for sigma_power in range(k+1):
                    remainder=k*d-eta_power*e-sigma_power*d
                    if remainder>=0 and remainder%5==0: actual.add((eta_power,sigma_power,remainder))
            expected={(0,k,0)}
            if k==3: expected.add((1,0,20*q+10))
            assert actual==expected,(q,k,actual)
    print("PASS: exact source-weight semigroup through third order, Q<=200")
def check_abstract_hamiltonian_identity():
    import sympy as sym
    r,v=sym.symbols("r v"); f=r**2*v+r**5*v**7+2*r**3*v**4; g=r**5+3*r**6*v**8+r**2*v**3; h=r**6
    bracket=lambda a,b:sym.diff(a,r)*sym.diff(b,v)-sym.diff(a,v)*sym.diff(b,r); source=bracket(f,g); df,dg=bracket(f,h)/source,bracket(g,h)/source
    assert sym.cancel(bracket(df,g)+bracket(f,dg))==0; print("PASS: independent rational Hamiltonian linearization identity")
if __name__ == "__main__":
    start=perf_counter()
    for q,coefficients in PROFILES.items(): check_bounded_kernels(q,coefficients)
    check_source_weight_semigroup(); check_abstract_hamiltonian_identity(); elapsed=perf_counter()-start; assert elapsed<60
    print(f"PASS: all checkpoint-4 regressions in {elapsed:.3f}s; no finite-data promotion")
