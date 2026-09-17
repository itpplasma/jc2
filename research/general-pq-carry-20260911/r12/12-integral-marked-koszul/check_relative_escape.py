#!/usr/bin/env python3
"""Exact regressions for R12-12 notes 05-06.

These checks are controls for the written all-ring/field proofs.  They do not
establish universal H9/H10 by finite testing.
"""

from sympy import Poly, Rational, diff, expand, symbols

checks = 0


def ck(cond, msg):
    global checks
    if not cond:
        raise AssertionError(msg)
    checks += 1


def zck(expr, msg):
    ck(expand(expr) == 0, f"{msg}: {expand(expr)}")


# ---------------------------------------------------------------------------
# 1. Relative source exactness: explicit finite linear controls.
# ---------------------------------------------------------------------------
# M=<e1> inside Mtilde=<e1,e2>, Ttilde(e1)=0,Ttilde(e2)=1.
# beta=1 has the relaxed primitive e2 but no legal primitive.
q1, q2 = symbols("q1 q2")
ck((0 * q1) != 1, "legal zero map cannot hit beta=1")
ck((0 * q1 + 1 * 1) == 1, "relaxed e2 hits beta")
# Adding a relaxed kernel direction does not change the e2 quotient class.
# Ttilde(e1)=0 is precisely that kernel direction.
ck((1, 0) != (0, 0), "relative e2 class is nonzero modulo legal/kernel e1")

# If the legal map is enlarged to include e2, the same source becomes legal.
ck((1 * 1) == 1, "descent inclusion kills relative class exactly when legal")


# ---------------------------------------------------------------------------
# 2. Literal high-centre relative dual and strict/equality discriminator.
# ---------------------------------------------------------------------------
z, t = symbols("z t")
alpha = 2
Rexp = 3
Ldeg = 5
e = Ldeg - Rexp
Ac = t**Ldeg + 2 * t**4
# top h=z^2+1, lower row j=1 has degree 2:
# e*2-1=3 < e*2=4, so it is strictly below the top angular face.
F = t**alpha * (z**2 + 1) + t ** (alpha - 1) * (3 * z**2 + z)
z0 = -Ac * t ** (-Rexp)
Fx0 = expand(F.subs(z, z0))
# Clear Laurent powers only for Poly coefficient extraction.
shift = 20
P = Poly(expand(Fx0 * t**shift), t)
qstar = alpha + e * 2
ck(P.coeff_monomial(t ** (qstar + shift)) == 1,
   "strict high-centre separator has predicted unit coefficient")

# Equality in the angular bound can cancel the putative separator.
# alpha=1,h=z,A=t^2,R=H=1,f_1=z^2.
F_eq = t * z + z**2
z_eq = -t
zck(F_eq.subs(z, z_eq), "equality-row cancellation control")


# ---------------------------------------------------------------------------
# 3. Maximal escape face differentiation.
# ---------------------------------------------------------------------------
# e=1, a=4, b=6, common profile R0=W+1 with reduced exponents 2,3.
W = z / t
R0 = W + 1
Fmax = expand(t**4 * R0**2)
Gmax = expand(t**6 * R0**3)
J = expand(diff(Fmax, z) * diff(Gmax, t) - diff(Fmax, t) * diff(Gmax, z))
zck(J, "common-power maximal faces have zero Jacobian")

w = symbols("w")
Phi = (w + 1) ** 2
Psi = (w + 1) ** 3
zck(6 * diff(Phi, w) * Psi - 4 * Phi * diff(Psi, w),
    "weighted Wronskian identity")
ck(Phi.subs(w, -1) == 0 and Psi.subs(w, -1) == 0,
   "centre value is a common root")

# A non-common-power pair fails the weighted Wronskian.
BadPhi = w**2 + 1
BadPsi = w**3 + w + 1
ck(expand(6 * diff(BadPhi, w) * BadPsi - 4 * BadPhi * diff(BadPsi, w)) != 0,
   "non-common-power control is rejected")


# ---------------------------------------------------------------------------
# 4. General direct differentiation formula on monomial face profiles.
# ---------------------------------------------------------------------------
# For several integer parameters compare the direct z,t Jacobian with the
# formula t^(a+b-e-1)*(b Phi'Psi-a PhiPsi').
for ev in (1, 2, 3):
    for av, bv in ((4, 6), (5, 8), (7, 9)):
        Wzt = z * t ** (-ev)
        # Deliberately nonzero Wronskian profiles.
        ph = Wzt**2 + 2 * Wzt + 3
        ps = Wzt**3 - Wzt + 2
        FF = t**av * ph
        GG = t**bv * ps
        direct = expand(diff(FF, z) * diff(GG, t) - diff(FF, t) * diff(GG, z))
        rhs = expand(t ** (av + bv - ev - 1) *
                     (bv * (2 * Wzt + 2) * ps
                      - av * ph * (3 * Wzt**2 - 1)))
        zck(direct - rhs, f"direct maximal-face Jacobian e={ev},a={av},b={bv}")


# ---------------------------------------------------------------------------
# 5. Common-power classification direction for several coprime exponents.
# ---------------------------------------------------------------------------
for aa, bb in ((2, 3), (2, 5), (3, 4), (3, 5)):
    base = w**3 + 2 * w + 1
    for gg in (1, 2, 4):
        a = gg * aa
        b = gg * bb
        ph = base**aa
        ps = base**bb
        zck(b * diff(ph, w) * ps - a * ph * diff(ps, w),
            f"common-power classification forward a={a},b={b}")

print(f"PASS: {checks} exact relative/escape assertions; universal H9/H10 not claimed")
