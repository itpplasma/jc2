#!/usr/bin/env python3
"""Exact certificate: the constant Pluecker separator on B_2 does not exist.

B_2 = C[q,z,r]/(z^2-1-4q^2 r), z=2w-1.
{q,z}=2q^2, {q,r}=z, {z,r}=4qr.
V=B_2/C; xi=q wedge(zr)-3z wedge(qr), beta(xi)=1.

This script checks the literal identity
  xi wedge xi = sum c_ab K_a wedge K_b + sum c_b xi wedge K_b,
where all K_a are in ker(beta). Consequently every linear functional Psi
on Lambda^4 V annihilating both ker(beta) wedge ker(beta) and
xi wedge ker(beta) also annihilates xi wedge xi. This rules out the
proposed constant quadratic separator on the FULL infinite-support union,
not just a bounded ansatz. It does not decide the single-bracket problem.

All coefficient data below are exact. No linear solve, numerical tolerance,
Groebner search, or finite-degree extrapolation occurs in verification.
Run: python verify_separator.py  (Python 3; SymPy)
"""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import combinations
import json
import sympy as s

q,z,r=s.symbols('q z r')
V=[z,r,q,r*z,r**2,q*z,q*r,q**2,r**2*z,q*r*z,q*r**2,q**2*z]
K_DATA = {0: {(0, 4): '1/2', (1, 3): '1'},
 2: {(0, 6): '1', (1, 5): '1', (2, 3): '1'},
 3: {(1, 6): '2', (2, 4): '1'},
 4: {(0, 7): '1/2', (2, 5): '1'},
 5: {(1, 7): '1/2', (2, 6): '1'},
 7: {(0, 10): '1', (1, 9): '2', (2, 8): '1'},
 8: {(1, 11): '1/2', (2, 9): '1'},
 9: {(0, 3): '-1/2', (2, 10): '1'},
 11: {(0, 9): '5', (1, 2): '-1', (3, 5): '1'},
 12: {(0, 10): '-1', (1, 9): '-1', (3, 6): '1'},
 13: {(1, 11): '-1', (3, 7): '1'},
 14: {(1, 9): '-2', (4, 5): '1'},
 16: {(0, 3): '1', (4, 7): '1'},
 17: {(1, 11): '1/2', (5, 6): '1'},
 18: {(2, 11): '2', (5, 7): '1'},
 19: {(1, 6): '-1', (3, 9): '3', (5, 8): '1'},
 20: {(3, 11): '1/2', (5, 9): '1'},
 21: {(0, 1): '1/12', (4, 11): '7/12', (5, 10): '1'},
 22: {(0, 5): '-1', (6, 7): '1'},
 23: {(3, 10): '1', (4, 9): '1/2', (6, 8): '1'},
 24: {(0, 1): '-1/12', (4, 11): '-1/12', (6, 9): '1'},
 26: {(0, 1): '-1/6', (4, 11): '5/6', (7, 8): '1'},
 27: {(0, 2): '-1/5', (6, 11): '6/5', (7, 9): '1'},
 28: {(0, 9): '-2', (7, 10): '1'}}
IDENTITY = [(('xi', 2), '2'),
 ((0, 4), '-454/135'),
 ((2, 2), '46/27'),
 ((3, 22), '332/135'),
 ((5, 9), '-1888/135'),
 ((5, 16), '332/135'),
 ((7, 27), '-182/9'),
 ((8, 21), '-728/15'),
 ((8, 24), '-17836/45'),
 ((8, 26), '-182/9'),
 ((9, 20), '-728/15'),
 ((11, 11), '592/135'),
 ((11, 28), '944/135'),
 ((12, 27), '-182/9'),
 ((13, 21), '-694/135'),
 ((13, 24), '-322/5'),
 ((13, 26), '-238/27'),
 ((14, 27), '-35/9'),
 ((16, 20), '-448/45'),
 ((17, 21), '5164/135'),
 ((17, 24), '10696/45'),
 ((17, 26), '70/27'),
 ((18, 23), '-182/15'),
 ((19, 22), '-1988/135'),
 ((28, 28), '236/27')]

K={i:{a:Q(c) for a,c in terms.items()} for i,terms in K_DATA.items()}
xi={(2,3):Q(1),(0,6):Q(-3)}

def wedge(a,b):
    out=defaultdict(Q)
    for ij,c in a.items():
        for kl,d in b.items():
            seq=ij+kl
            if len(set(seq))<4:
                continue
            sign=(-1)**sum(seq[i]>seq[j] for i in range(4) for j in range(i+1,4))
            out[tuple(sorted(seq))]+=sign*c*d
    return {a:c for a,c in out.items() if c}

def bracket_local(f,g):
    # Independent faithful localization oracle: substitute FIRST, differentiate SECOND.
    rr=(z*z-1)/(4*q*q)
    f,g=f.subs(r,rr),g.subs(r,rr)
    return s.cancel(2*q*q*(s.diff(f,q)*s.diff(g,z)-s.diff(f,z)*s.diff(g,q)))

def beta(a):
    return s.cancel(sum(s.Rational(c.numerator,c.denominator)*bracket_local(V[i],V[j])
                        for (i,j),c in a.items()))

def main():
    assert beta(xi)==1
    for i,k in K.items():
        assert beta(k)==0, ('nonkernel',i,beta(k))
    rhs=defaultdict(Q)
    for (a,b),c in IDENTITY:
        for t,v in wedge(xi if a=='xi' else K[a],K[b]).items():
            rhs[t]+=Q(c)*v
    rhs={t:v for t,v in rhs.items() if v}
    lhs=wedge(xi,xi)
    assert lhs=={(0,2,3,6):Q(-6)}
    assert rhs==lhs, (rhs,lhs)
    print(json.dumps({'status':'PASS','kernel_vectors':len(K),
        'certificate_terms':len(IDENTITY),'ambient_basis_size':len(V),
        'all_four_vector_coordinates_checked':len(list(combinations(range(len(V)),4))),
        'scope':'exact universal nonexistence of the specified constant quadratic separator; not JC2'},indent=2))

if __name__=='__main__':
    main()
