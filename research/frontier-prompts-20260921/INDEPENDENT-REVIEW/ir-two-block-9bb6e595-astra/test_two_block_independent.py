#!/usr/bin/env python3
"""Exact review controls for the frozen two-block UNIVERSAL theorem.

This is an independently written finite algebra/group checker, NOT a topology
or universality prover. See review.md for the proof and source applicability.
Requires Python >= 3.10 and SymPy. No network, external data, or upstream code.

Run: python test_two_block_independent.py --json execution.json
Deliberate bad certificates: --mutant NAME (must exit nonzero).
"""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import platform
import sys
import unittest
from pathlib import Path
from typing import Iterable
import sympy as sp

T, t, u, v, tau, w, z = sp.symbols('T t u v tau w z')
Perm = tuple[int, ...]
MUTANT = ''

def compose(a: Perm, b: Perm) -> Perm:
    if len(a) != len(b):
        raise ValueError('Permutation sizes differ')
    return tuple(a[b[i]] for i in range(len(a)))

def inverse(a: Perm) -> Perm:
    if sorted(a) != list(range(len(a))):
        raise ValueError('Not a permutation')
    return tuple(a.index(i) for i in range(len(a)))

def cycle(n: int, *letters: int) -> Perm:
    a = list(range(n))
    if len(set(letters)) != len(letters) or any(i < 0 or i >= n for i in letters):
        raise ValueError('Invalid cycle')
    for x, y in zip(letters, letters[1:] + letters[:1]):
        a[x] = y
    return tuple(a)

def conjugate(g: Perm, a: Perm) -> Perm:
    return compose(compose(g, a), inverse(g))

def power(a: Perm, exponent: int) -> Perm:
    result = tuple(range(len(a)))
    if exponent < 0:
        return power(inverse(a), -exponent)
    for _ in range(exponent):
        result = compose(result, a)
    return result

def generated(generators: Iterable[Perm], n: int, limit: int = 10000) -> set[Perm]:
    gens = list(generators)
    for g in gens:
        inverse(g)  # validates actual bijections
        if len(g) != n:
            raise ValueError('Incorrect carrier')
    identity = tuple(range(n))
    group, todo = {identity}, [identity]
    while todo:
        a = todo.pop()
        for b in gens:
            c = compose(a, b)
            if c not in group:
                group.add(c)
                todo.append(c)
                if len(group) > limit:
                    raise RuntimeError('Finite group search exceeded stated limit')
    return group

def is_abelian(group: set[Perm]) -> bool:
    return all(compose(a,b) == compose(b,a) for a in group for b in group)

def normal(subgroup: set[Perm], group: set[Perm]) -> bool:
    return all(conjugate(g,a) in subgroup for g in group for a in subgroup)

def common_polynomial(p: sp.Expr, q: sp.Expr) -> sp.Expr:
    """Common-fibre conjugate polynomial in Q(t)[T]: gcd of the differences.

    Its degree equals [C(t):C(p,q)] for these exact rational examples.
    Field degree over C(p) is deg(p), NOT this gcd degree.
    """
    field = sp.QQ.frac_field(t)
    first = sp.Poly(p.subs(t,T)-p, T, domain=field)
    second = sp.Poly(q.subs(t,T)-q, T, domain=field)
    return sp.gcd(first, second).monic().as_expr()

def intermediate_degree(p: sp.Expr, m: sp.Expr) -> int:
    n = int(sp.degree(p,t))
    residual = int(sp.degree(common_polynomial(p,m),T))
    if not n or not residual or n % residual:
        raise ValueError('Invalid finite field tower')
    return n // residual

def check_premises(p: sp.Expr, q: sp.Expr, m: sp.Expr) -> None:
    poly = sp.Poly(p,t)
    if poly.degree() < 1 or poly.LC() != 1:
        raise ValueError('Expected a monic, nonconstant p')
    if sp.degree(common_polynomial(p,q),T) != 1:
        raise ValueError('q does not generate C(t) over C(p)')
    if intermediate_degree(p,m) != 2:
        raise ValueError('Intermediate field is not quadratic')

def norm_polynomial(p: sp.Expr, q: sp.Expr) -> sp.Expr:
    return sp.expand(sp.resultant(p-u, v-q, t))

def jet_vector(f: sp.Expr, cutoff: int) -> sp.Matrix:
    jet = sp.series(f,w,0,cutoff).removeO().expand()
    return sp.Matrix([jet.coeff(w,j) for j in range(cutoff)])

def protected_constraint(cutoff: int) -> sp.Matrix:
    """Literal jets for C/280's infinity ring; no semigroup-only membership.

    The proof certifies cutoff 14; cutoff 7 is intentionally invalid as a
    complete test, but useful for the under-truncation negative control.
    """
    X = w**2*(1+w**3)/(1+sp.Rational(3,2)*w**3)
    Z = w**6/(1+sp.Rational(3,2)*w**3)
    ring = [jet_vector(X**a*Z**b,cutoff)
            for a in range(cutoff//2+1) for b in range(cutoff//6+1)
            if 2*a+6*b < cutoff]
    B = sp.Matrix.hstack(*ring)
    annihilators = B.T.nullspace()
    if not annihilators:
        return sp.zeros(0,6)
    left = sp.Matrix.hstack(*annihilators).T
    directions = sp.Matrix.hstack(*[jet_vector(w**(6-j)/(1+sp.Rational(3,2)*w**3),cutoff)
                                    for j in range(6)])
    return left*directions

class ExactControls(unittest.TestCase):
    def test_01_author_field_tower(self):
        p,q,m = t**4-2*t**2,t**5,t**2
        check_premises(p,q,m)
        self.assertEqual(common_polynomial(p,q),T-t)
        self.assertEqual(common_polynomial(p,m),T**2-t**2)
        self.assertEqual(intermediate_degree(p,m),2)

    def test_02_literal_author_slice(self):
        p,q,m = t**4-2*t**2,t**5,t**2
        intercept = 31 if MUTANT=='author-intercept' else 32
        expected = ((v-4*tau)**2-intercept**2)*((v+2*tau)**2+32)
        actual = norm_polynomial(p,q+tau*m).subs(u,8)
        self.assertEqual(sp.expand(actual-expected),0)
        self.assertEqual(sp.gcd(p-8,sp.diff(p,t)),1)
        self.assertNotEqual(sp.discriminant(actual.subs(tau,0),v),0)

    def test_03_boundary_field_tower(self):
        p,q,m = t**4,t**8+t**5,t**2
        check_premises(p,q,m)
        self.assertEqual(sp.cancel((q-p**2)/p),t)
        self.assertEqual(intermediate_degree(p,m),2)
        self.assertEqual(sp.gcd(sp.degree(p,t),sp.degree(q,t)),4)

    def test_04_boundary_all_parameter_degree_certificate(self):
        # Symbolic degree-4/degree-5 certificate, not a sampling inference.
        p,q,m=t**4,t**8+t**5,t**2
        transformed = sp.Poly(sp.expand(q+tau*m-p**2),t)
        self.assertEqual(transformed.degree(),5)
        self.assertEqual(transformed.LC(),1)
        self.assertEqual(sp.gcd(4,5),1)
        for parameter in [-2,-1,0,1,2]:
            self.assertEqual(common_polynomial(p,q+parameter*m),T-t)

    def test_05_exact_cusp_equation(self):
        p,q = t**4,t**8+t**5
        f = (v-u**2)**4-u**5
        self.assertEqual(sp.expand(f.subs({u:p,v:q})),0)
        self.assertEqual(sp.expand(norm_polynomial(p,q)-f),0)

    def test_06_nonabelian_cusp_quotient(self):
        a,b=cycle(5,0,1,2,3),cycle(5,0,1,2,3,4)
        self.assertEqual(power(a,4),power(b,5))
        self.assertNotEqual(compose(a,b),compose(b,a))
        size=119 if MUTANT=='cusp-order' else 120
        self.assertEqual(len(generated([a,b],5)),size)

    def test_07_finite_ring_membership_is_not_assumed(self):
        semigroup={4*a+5*b for a in range(10) for b in range(10)}
        self.assertEqual([j for j in range(12) if j not in semigroup],[1,2,3,6,7,11])
        self.assertTrue(set(range(12,16)).issubset(semigroup))
        self.assertNotIn(2,semigroup)
        # These four consecutive orders and closure under +4 certify the tail.

    def test_08_one_block_mutation_is_not_the_theorem(self):
        p,q,m=t**4,t**8+t**5,t**4
        self.assertEqual(intermediate_degree(p,m),1)
        with self.assertRaises(ValueError): check_premises(p,q,m)
        self.assertEqual(sp.expand(norm_polynomial(p,q+tau*m)-((v-u**2-tau*u)**4-u**5)),0)

    def test_09_nonprimitive_q_rejected(self):
        p,q,m=t**4,t**2,t**2
        with self.assertRaises(ValueError): check_premises(p,q,m)
        self.assertEqual(common_polynomial(p,q),T**2-t**2)
        expected=(v**2-(1+tau)**2*u)**2
        self.assertEqual(sp.expand(norm_polynomial(p,q+tau*m)-expected),0)

    def test_10_exceptional_nonbirational_member_allowed(self):
        p,q,m=t**6,t**2+t**3,t**3
        check_premises(p,q,m)
        self.assertEqual(common_polynomial(p,q),T-t)
        self.assertEqual(intermediate_degree(p,m),2)
        self.assertEqual(common_polynomial(p,q-m),T**2-t**2)
        exponent=1 if MUTANT=='exception-multiplicity' else 2
        self.assertEqual(sp.expand(norm_polynomial(p,q-m)-(v**3-u)**exponent),0)

    def test_11_normality_and_fusion_do_not_replace_commutation(self):
        G=generated([cycle(3,0,1),cycle(3,1,2)],3)
        A=B=G
        self.assertTrue(normal(A,G) and normal(B,G))
        self.assertEqual(A,B)
        self.assertFalse(is_abelian(G))

    def test_12_abstract_swap_is_not_actual_fusion(self):
        A=generated([cycle(6,0,1),cycle(6,1,2)],6)
        B=generated([cycle(6,3,4),cycle(6,4,5)],6)
        G=generated(list(A|B),6)
        self.assertEqual(len(G),36)
        self.assertTrue(normal(A,G) and normal(B,G))
        self.assertTrue(all(compose(a,b)==compose(b,a) for a in A for b in B))
        swap=(3,4,5,0,1,2)
        self.assertEqual({conjugate(swap,a) for a in A},B)
        self.assertNotEqual(A,B)
        self.assertFalse(is_abelian(G))

    def test_13_frozen_S3_rewhiskering(self):
        a,b,g=cycle(3,0,1),cycle(3,1,2),cycle(3,0,2)
        self.assertEqual(len(generated([a,b],3)),6)
        self.assertEqual(conjugate(g,b),a)
        aligned_size=6 if MUTANT=='connector-generation' else 2
        self.assertEqual(len(generated([a,conjugate(g,b)],3)),aligned_size)
        self.assertEqual(len(generated([conjugate(g,a),conjugate(g,b)],3)),6)

    def test_14_C295_polynomial_and_tube_controls(self):
        f=z**5+z**2
        residual=z**3+2*t*z**2+3*t**2*z+4*t**3+1
        self.assertEqual(sp.expand((z-t)**2*residual-(f-f.subs(z,t)-sp.diff(f,z).subs(z,t)*(z-t))),0)
        J=sp.discriminant(residual,z)
        self.assertEqual(sp.expand(J-(-200*t**6-140*t**3-27)),0)
        H=(20*t**3+2)*J
        self.assertEqual(sp.degree(sp.gcd(H,sp.diff(H,t)),t),0)
        tube=generated([cycle(5,0,1),cycle(5,2,3),cycle(5,3,4)],5)
        aligned=generated([cycle(5,0,1),cycle(5,1,2),cycle(5,2,3)],5)
        ambient=generated([cycle(5,j,j+1) for j in range(4)],5)
        self.assertEqual((len(tube),len(aligned),len(ambient)),(12,24,120))
        self.assertTrue(all(a[4]==4 for a in aligned))

    def test_15_C99_literal_mixed_braid_not_product(self):
        U=sp.Matrix([[1,1],[0,1]])
        V=sp.Matrix([[1,0],[-1,1]])
        self.assertEqual(U*V*U,V*U*V)
        A,B=V*U*V.inv(),U*V*U.inv()
        self.assertEqual(A*B*A.inv()*B.inv(),sp.Matrix([[17,-4],[-4,1]]))

    def test_16_C277_nonpower_is_not_birationality(self):
        p=t**4+t**2
        q=t**6+sp.Rational(3,2)*t**4+sp.Rational(3,8)*t**2
        self.assertEqual(common_polynomial(p,q),T**2-t**2)
        self.assertLess(sp.degree(sp.gcd(p,sp.diff(p,t)),t),2)

    def test_17_C277_contact_upper_bound_not_equality(self):
        p=t**4+t
        q=t**6+sp.Rational(3,2)*t**3+sp.Rational(3,8)
        contact=sp.expand(q**2-p**3)
        self.assertEqual(contact,t**3/8+sp.Rational(9,64))
        self.assertEqual(sp.degree(contact,t),3)
        self.assertEqual(common_polynomial(p,q),T-t)

    def test_18_C277_actual_four_point_carrier(self):
        p,q=t**4+t,t**6+sp.Rational(3,2)*t**3
        self.assertEqual(sp.gcd(p,sp.diff(p,t)),1)
        mod=t**3+1
        columns=[]
        for f in [sp.Integer(1),t**2,p,q]:
            r=sp.rem(f,mod,t)
            columns.append(sp.Matrix([sp.expand(r).coeff(t,j) for j in range(3)]))
        self.assertEqual(sp.Matrix.hstack(*columns).rank(),2)
        self.assertEqual(sp.rem(q,mod,t),-sp.Rational(1,2))

    def test_19_protected_shear_only_actual_ring(self):
        C=protected_constraint(14)
        kernel=sp.Matrix.hstack(*C.nullspace())
        expected=sp.Matrix.hstack(sp.Matrix([1,0,0,0,0,0]),sp.Matrix([0,1,0,0,1,0]))
        self.assertEqual(kernel.cols,2)
        self.assertEqual(sp.Matrix.hstack(kernel,expected).rank(),2)
        direction=sp.Matrix([0,0,1,0,0,0]) if MUTANT=='protected-direction' else sp.Matrix([0,1,0,0,1,0])
        self.assertEqual(C*direction,sp.zeros(C.rows,1))
        self.assertNotEqual(C*sp.Matrix([0,0,1,0,0,0]),sp.zeros(C.rows,1))

    def test_20_undertruncation_false_positive(self):
        C=protected_constraint(7)
        t2=sp.Matrix([0,0,1,0,0,0])
        self.assertEqual(C*t2,sp.zeros(C.rows,1))
        # This is NOT an accepted membership certificate at the true conductor.
        true_cutoff=7 if MUTANT=='conductor-cutoff' else 14
        full=protected_constraint(true_cutoff)
        self.assertNotEqual(full*t2,sp.zeros(full.rows,1))


def main() -> int:
    global MUTANT
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json',type=Path)
    parser.add_argument('--mutant',choices=['author-intercept','cusp-order','exception-multiplicity','connector-generation','protected-direction','conductor-cutoff'],default='')
    args=parser.parse_args()
    MUTANT=args.mutant
    stream=io.StringIO()
    result=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ExactControls))
    text=stream.getvalue()
    print(text,end='')
    record={
        'specification':'Frozen universal two-block theorem: finite exact controls only',
        'source_commit':'9bb6e5951cd4a5c24a2dcc872dfa319e6d46c697',
        'source_git_blob':'c0db4deef5491452fbf03d0f6ffdd747de8fdc44',
        'python':platform.python_version(),'sympy':sp.__version__,
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'mutant':MUTANT or None,'tests_run':result.testsRun,
        'failures':len(result.failures),'errors':len(result.errors),
        'failed_tests':[str(test) for test,_ in result.failures+result.errors],
        'exit_code':0 if result.wasSuccessful() else 1,
        'limits':['No universal topology proof by computation','No source/Keller realization','No all-degree enumeration','No Lean or repository gate','No upstream byte-for-byte checker replay'],
        'log':text,
    }
    if args.json:
        args.json.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    return record['exit_code']

if __name__=='__main__':
    sys.exit(main())
