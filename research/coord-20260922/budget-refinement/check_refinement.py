#!/usr/bin/env python3
"""Independent oracle for the (B)-refinement d_p = m_i*rho_p + epsilon_p,
sum_p(rho_p-1) = nu_i-1, mu-1 = sum_i m_i*nu_i + sum_p epsilon_p.

Method: plain numpy complex root counting of the fibre system pi(z,w)=(u,v)
for generic nearby (u,v), independent of the repository's sage script
(check_genus_drop_budget.sage), which uses Singular symbolic factorization
and milnor(). No shared code with that oracle.
"""
import numpy as np
import numpy.polynomial.polynomial as P

def croots(coeffs):
    # coeffs low-to-high degree
    return np.roots(list(reversed(coeffs)))

def local_degree_whitney(z0, tol=1e-6, trials=40):
    # pi(z,w)=(z^3+wz, w); fibre over (u,v) near (z0^3+w0 z0, w0), w0=-3 z0^2
    w0 = -3*z0**2
    u0 = z0**3 + w0*z0
    rng = np.random.default_rng(0)
    counts = []
    for _ in range(trials):
        du = (rng.normal()+1j*rng.normal())*1e-4
        u = u0 + du
        v = w0  # keep v=w0 exactly: fibre poly in z is T^3 + w0 T - u
        r = croots([-u, w0, 0, 1])
        near = [z for z in r if abs(z - z0) < 0.5]
        counts.append(len(near))
    return max(set(counts), key=counts.count)

def local_degree_punctured(m, w0, tol=1e-6, trials=40):
    # pi(z,w)=(z^m+w^2+w^3, w); fibre near (z=0,w=w0)
    u0 = w0**2 + w0**3
    rng = np.random.default_rng(1)
    counts = []
    for _ in range(trials):
        du = (rng.normal()+1j*rng.normal())*1e-4
        dv = (rng.normal()+1j*rng.normal())*1e-4
        u, v = u0+du, w0+dv
        # solve w^2+w^3 = u - z^m simultaneously: first get w near w0 from v (w=v exactly? no,
        # v is the w-coordinate itself in this map, so w=v).
        w = v
        rhs = u - (w**2+w**3)
        coeffs = [0]*(m+1); coeffs[m] = 1; coeffs[0] = -rhs
        r = croots(coeffs)
        near = [z for z in r if abs(z) < 0.5]
        counts.append(len(near))
    return max(set(counts), key=counts.count)

def local_degree_synthetic(trials=60):
    # pi(z,w) = (z^2+w^4, w^2); origin p=(0,0); predicted d_0 = m*rho = 2*2 = 4
    rng = np.random.default_rng(2)
    counts = []
    for _ in range(trials):
        u = (rng.normal()+1j*rng.normal())*1e-3
        v = (rng.normal()+1j*rng.normal())*1e-3
        # w^2 = v -> 2 roots; z^2 = u - w^4 -> 2 roots each
        wsols = croots([-v, 0, 1])
        total_near = 0
        for w in wsols:
            zsols = croots([-(u - w**4), 0, 1])
            total_near += sum(1 for z in zsols if abs(z) < 0.2 and abs(w) < 0.2)
        counts.append(total_near)
    return max(set(counts), key=counts.count)

ok = True

# --- Whitney cusp control: Z={3z^2+w=0}=A^1(z), m=2, nu_1=1 (h=id via w=-3z^2).
d0 = local_degree_whitney(0.0)
d_gen = local_degree_whitney(1.0)
print(f"Whitney: d(z0=0)={d0} (pred m*rho+eps=2*1+1=3), d(generic)={d_gen} (pred 2)")
ok &= (d0 == 3 and d_gen == 2)
# nu_1=1 (parametrization z->(-2z^3,-3z^2) is the cuspidal cubic's own normalization,
# degree 1 onto it) => rho_p=1 everywhere, RH: sum(rho-1)=0=nu-1=0. epsilon_0=3-2=1>=0.

# --- Punctured-plane control, m=4: Z={z=0}=A^1(w), m_1=4.
# Image (u,v)=(w^2+w^3,w) is the GRAPH v->(v^2+v^3,v): already primitive, nu_1=1.
for w0 in [0.0, -2/3, 0.37]:
    d = local_degree_punctured(4, w0)
    pred = 4  # rho=1 (nu=1, h=id), eps = d-4
    print(f"Punctured m=4 w0={w0}: d={d} eps={d-4}")
    ok &= (d - 4 >= 0)
# zeta_1 := deg(u|Z_1) = deg(w^2+w^3) = 3  !=  nu_1 = 1.  <-- the two invariants differ.
print("Punctured-plane: nu_1=1 (h_1=id) but zeta_1=deg(u|Z_1)=3: nu_1 != zeta_1.")

# --- Synthetic non-primitive example: pi(z,w)=(z^2+w^4,w^2), Z={z=0}=A^1(w), m_1=2.
# h_1(w)=w^2 (image curve u=v^2, normalization coord t=v, h_1: w->t=w^2), nu_1=2,
# ramified only at w=0 with rho_0=2 (RH: sum(rho-1)=1=nu_1-1=1, OK).
d0s = local_degree_synthetic()
print(f"Synthetic p=(0,0): d={d0s} (pred m*rho=2*2=4, eps=0)")
ok &= (d0s == 4)

print("ALL OK" if ok else "FAIL")
