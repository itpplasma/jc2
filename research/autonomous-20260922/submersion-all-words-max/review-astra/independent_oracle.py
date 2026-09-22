"""Finite calibration via ambient critical minors, not endpoint classification."""
import hashlib
import json
from pathlib import Path
import sympy as s

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent
for name, expected in {
    'proof.md': 'f636c615604863fe1103ec00b2690c11fbcb65a3d875b81f36154e68d49228bf',
    'candidate.patch': 'bc7bb009873c91662cd7429e70e995ab1eaa69a28e0c5836a81b44fee1f10172',
}.items():
    assert hashlib.sha256((PARENT / name).read_bytes()).hexdigest() == expected

x, w, v = s.symbols('x w v')
G = x*x*w-v*(v-1)
cases = [
    ('identity', x, w, False),
    ('swap', w, x, True),
    ('positive_resonance', w+1, 2*x, True),
    ('positive_resonance_nonlinear_p', w+x*x, 2*x, False),
    ('negative_resonance_constant_branch', 4*w, x, False),
    ('negative_resonance_shift', 4*w, x+1, False),
    ('negative_nonresonant_scale', 2*w, 3*x, True),
    ('bounded_U_wrong_end', x+w*w, w, False),
    ('bounded_offset', w+1, x, False),
]
rows=[]
for name, U, V, expected in cases:
    jac = s.expand(s.diff(U,x)*s.diff(V,w)-s.diff(U,w)*s.diff(V,x))
    assert jac != 0 and not jac.free_symbols
    F = s.expand(U+U*U*V*V)
    # Smooth G=0: criticality is rank(dG,dF)<2 in ambient A^3.
    J = s.Matrix([[s.diff(G,q) for q in (x,w,v)],
                  [s.diff(F,q) for q in (x,w,v)]])
    minors = [J[:,[i,j]].det() for i,j in ((0,1),(0,2),(1,2))]
    basis = s.groebner([G]+minors,v,w,x,domain=s.QQ)
    actual = list(basis) == [1]
    assert actual == expected, (name, list(basis))
    rows.append(dict(name=name, submersion=actual,
                     retained_degree=str(s.degree(F.subs(x,0),w)),
                     critical_basis=[str(p) for p in basis]))

# Explicit automorphism words, including affine equal-pole cancellation,
# check the coordinate lemma directly by Laurent substitution.
words=[('initial', x,w)]
A,B=x,w
for j in range(1,5):
    # A nonlinear triangular map, then an invertible affine mixture.
    A,B=s.expand(A+B**2+j),B
    A,B=s.expand(2*A+B+1),s.expand(A+B-1)
    words.append((f'word_{j}',A,B))
    # Affine cancellation of the equal leading poles recovers B.
    words.append((f'cancel_{j}',s.expand(A-2*B),s.expand(A-B)))
bounded_checks=0
for name,A,B in words:
    for H in (A,B):
        R=s.expand(H.subs(w,-s.Rational(1,4)/x**2))
        powers=[term.as_powers_dict().get(x,0) for term in s.Add.make_args(R)]
        if min(powers)>=0:
            assert s.diff(H,w)==0 and s.degree(H,x)==1, (name,'zero',H)
        if max(powers)<=0:
            assert s.diff(H,x)==0 and s.degree(H,w)==1, (name,'infinity',H)
        bounded_checks+=2

result=dict(ambient_cases=rows, coordinate_endpoint_checks=bounded_checks,
            coefficient_field='QQ; critical ideals interpreted over C',
            ambient_variable_order=['v','w','x'],
            oracle_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            scope='Finite calibration only; no universal proof by enumeration')
(HERE/'oracle-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(f'PASS: {len(rows)} ambient critical ideals; {bounded_checks} endpoint checks')
