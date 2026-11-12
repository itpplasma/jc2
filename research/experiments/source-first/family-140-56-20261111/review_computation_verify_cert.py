"""Check the certificate 1 = sum_i h_i e_i for the reviewer's m = 2, f1 = 0 system with sympy (exact rationals).
usage: python3 review_computation_verify_cert.py EQUATIONS.m2 COFACTORS.txt
The equations are those written by review_computation_nf.sage (2 f1=0 keller); the cofactors were found with
Singular's lift and are verified here independently."""
import sys, re, sympy as sp
s = open(sys.argv[1]).read()
vs = re.search(r'QQ\[(.*?),MonomialOrder', s).group(1).split(',')
eqs = [e.strip() for e in s[s.index('ideal(') + 6:s.index(');\nt0')].split(',\n')]
cof = [l.strip() for l in open(sys.argv[2]) if l.strip()]
assert len(eqs) == len(cof), (len(eqs), len(cof))
loc = dict(zip(vs, sp.symbols(vs)))
tot = sum(sp.expand(sp.sympify(c.replace('^', '**'), locals=loc) * sp.sympify(e.replace('^', '**'), locals=loc))
          for e, c in zip(eqs, cof) if c != '0')
print('%d equations, %d nonzero cofactors; sum h_i e_i = %s' % (len(eqs), sum(c != '0' for c in cof), sp.expand(tot)))
