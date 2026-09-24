"""Exact algebraic calibrations for the queue. Not source-realization proofs.

Requires SymPy. Core query tests do not require this optional CAS dependency.
"""
import unittest
try:
    import sympy as s
except ImportError:
    s = None

@unittest.skipIf(s is None, 'Optional SymPy dependency unavailable')
class ReplenishmentProbes(unittest.TestCase):
    def test_m9_constant_difference(self):
        X,Y,a,b0,b1=s.symbols('X Y a b0 b1')
        g0=Y**2-(X-b0)*(X+a+b0/2)**2
        g1=Y**2-(X-b1)*(X+a+b1/2)**2
        difference=(g1-g0).subs(a,-s.Rational(3,4)*(b0+b1))
        self.assertEqual(s.expand(difference-(b1-b0)**3/16),0)

    def test_paired_pencil_values(self):
        X,Y=s.symbols('X Y')
        F=16*Y**2-16*X**3+24*X**2-9*X
        points=s.solve([s.diff(F,X),s.diff(F,Y)],[X,Y])
        values=sorted(s.simplify(F.subs({X:a,Y:b})) for a,b in points)
        self.assertEqual(values,[-1,0])
        for a,b in points:
            self.assertNotEqual(s.det(s.hessian(F,(X,Y))).subs({X:a,Y:b}),0)
        self.assertEqual(s.expand(16*(Y**2-(X-1)*(X-s.Rational(1,4))**2)-(F+1)),0)

    def test_g14_distinct_fold_discriminant(self):
        t,X=s.symbols('t X')
        p=t**4-s.Rational(16,3)*t**3+6*t**2
        actual=s.discriminant(p-X,t)
        expected=-s.Rational(256,3)*X*(X+9)*(3*X-5)
        self.assertEqual(s.expand(actual-expected),0)
        self.assertEqual(p.subs(t,1),s.Rational(5,3))
        self.assertEqual(p.subs(t,3),-9)

    def test_finite_residue_degree_and_norm(self):
        t,z=s.symbols('t z')
        h=(t-1)**2*(t+2)
        for degree in (2,3,4):
            pull=s.expand(h.subs(t,z**degree+z))
            self.assertEqual(s.degree(pull,z),degree*s.degree(h,t))
            norm=s.resultant(z**degree+z-t,h,z)
            self.assertEqual(s.expand(norm-h**degree),0)

    def test_omitted_value_requires_finite_hypothesis(self):
        z=s.symbols('z')
        numerator, denominator=s.fraction(1/z)
        self.assertEqual(numerator,1)
        self.assertEqual(denominator,z)
        # t=1/z on Gm misses the finite zero t=0; not a finite map to A1.

if __name__ == '__main__': unittest.main()
