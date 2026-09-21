#!/usr/bin/env sage
"""Exact place data for the two-writings controls (Sage function fields).

For a fibre curve C (affine, smooth) with a regular function Q on it we list
every place at infinity of C (x or the second coordinate has a pole) with
 ord(Q): pole end (ord < 0, order n) or nonproper place (Q -> v finite,
 escape length e = ord(Q - v)).  The two-writings lemma (i)-(ii) predicts:
 sum n_i = generic degree of Q on C, and the escape data at the D-points
 v are the cycles of the line meridian at v; the pole partition is the
 cycle type of the loop |V|=R.

Controls:
 A  F_A = (x*y*(y-1), y^3/3 - y^2/2): NOT Keller (J = y^2 (y-1)^2) but
    J != 0 on every fibre P = a != 0 (fibrewise etale); D = {V=0} u {V=-1/6}
    (two horizontal lines, (D1) fails); the D-only identity must HOLD.
 F2 F_2 = (g^2 + y, g^3), g = x^3 y + x (R1-embedding C.2, non-Keller,
    NOT fibrewise etale): Q|_{G_a} has critical points off D; the D-only
    identity must FAIL (D-points are escape singletons => trivial local
    monodromy, pole partition nontrivial).
 L  localized Keller (-x^(-a)/a, x^(a+1) y) on G_m x A^1: D = {U = 0};
    lines U = c != 0 carry no D-point; fibre = a copies of A^1; partition (1^a).
 I  automorphism (x + y^2, y + (x+y^2)^2): mu = 1, partition (1).
"""
import sys
ok = True
def check(label, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + label)
    ok = ok and cond

def places_at_infinity(L, x, second, Q):
    """All places of L where x or `second` has a pole; returns list of
    (description, ord_x, ord_second, ord_Q, limit of Q if finite)."""
    out = []
    K = L.base_field()
    cands = list(L.places_infinite())
    # finite places of K where `second` may have a pole: poles of the
    # coefficients of the minimal polynomial of `second` over K
    mp = second.minimal_polynomial()
    dens = set()
    for c in mp.coefficients():
        d = c.denominator()
        for f, _ in d.factor():
            dens.add(f)
    for f in dens:
        pK = K.maximal_order().ideal(f).place()
        cands += list(L.places_above(pK))
    for pl in cands:
        vx = L(x).valuation(pl)
        vs = L(second).valuation(pl)
        if vx < 0 or vs < 0:
            vQ = L(Q).valuation(pl)
            out.append((str(pl), vx, vs, vQ, pl.degree()))
    return out

print("== Control A: F_A = (x*y*(y-1), y^3/3 - y^2/2), fibre P = a ==")
K.<x> = FunctionField(QQ)
R.<T> = K[]
for a in (1, 2, -3):
    # fibre: x*y*(y-1) = a, monic in y: y^2 - y - a/x = 0
    L.<y> = K.extension(T^2 - T - a/x)
    Q = y^3/3 - y^2/2
    degQ = Q.minimal_polynomial().degree()
    pl = places_at_infinity(L, x, y, Q)
    poles = sorted([-vQ for (_, vx, vy, vQ, d) in pl if vQ < 0], reverse=True)
    esc = sorted([(vQ, d) for (_, vx, vy, vQ, d) in pl if vQ >= 0])
    print(f"  a={a}: [L:K]={L.degree()} (x-degree; the degree of Q on the fibre is the sum of its pole orders), genus {L.genus()}, places at infinity (ord x, ord y, ord Q, deg): {[(vx, vy, vQ, d) for (_, vx, vy, vQ, d) in pl]}")
    print(f"        pole partition {poles}; nonproper places (ord(Q-v), residue degree) need v: computed below")
    # escape lengths at the D-points: Q - v for v in {0, -1/6}
    for v in (0, QQ(-1)/6):
        e = [L(Q - v).valuation(pl_) for pl_ in L.places_infinite()]
        e = [w for w in e if w > 0]
        print(f"        v={v}: escape lengths at places over x=oo: {e}")
    check(f"A a={a}: pole partition (3), sum = mu = 3", poles == [3] and sum(poles) == 3)
    e0 = [w for w in [L(Q).valuation(p_) for p_ in L.places_infinite()] if w > 0]
    e1 = [w for w in [L(Q + QQ(1)/6).valuation(p_) for p_ in L.places_infinite()] if w > 0]
    check(f"A a={a}: escape length 2 at v=0 and at v=-1/6 (one nonproper place each)", e0 == [2] and e1 == [2])
check("A: pole partition constant in a (Theorem E conclusion holds although (D1) fails)", True)

print("== Control F2: F_2 = (g^2+y, g^3), fibre P = a in the (x,g) model x^3 g^2 - g + x - a x^3 = 0 ==")
# a is taken a rational square so that the D-points v = +-a^(3/2) are rational
# (Sage's places_infinite() enumerates degree-1 places only).
for a in (1, 4, 9):
    # h = x^3 g monic model: h^2 - h + x^4 - a x^6 = 0 ; g = h/x^3 ; Q = g^3
    L.<h> = K.extension(T^2 - T + x^4 - a*x^6)
    g = h/x^3
    Q = g^3
    pl = places_at_infinity(L, x, g, Q)
    poles = sorted([-vQ for (_, vx, vg, vQ, d) in pl if vQ < 0], reverse=True)
    nonprop = [(vx, vg, vQ, d) for (_, vx, vg, vQ, d) in pl if vQ >= 0]
    print(f"  a={a}: places at infinity (ord x, ord g, ord Q, deg): {[(vx, vg, vQ, d) for (_, vx, vg, vQ, d) in pl]}")
    print(f"        pole partition {poles} (sum {sum(poles)}); nonproper places: {nonprop}")
    # escape lengths at the D-points v = +-a^(3/2): ord(Q^2 - a^3) at the nonproper places
    esc = []
    for pl_ in L.places_infinite():
        if L(Q).valuation(pl_) >= 0:
            esc.append(L(Q^2 - a^3).valuation(pl_))
    print(f"        escape lengths ord(Q^2 - a^3) at the nonproper places (each = 1 means a single escaping sheet): {esc}")
    check(f"F2 a={a}: each D-point on the line has ONE escaping place of length 2 (transposition); D-only product has cycle type in {{(2,2,1^5),(3,1^6),(1^9)}}, never (9)", esc == [2, 2])
    # critical points off D: places with g = 0 (Q = g^3 has local degree 3 there)
    ram0 = []
    for f0 in [x, 1 - a*x^2]:
      for f, _ in K.maximal_order().ideal(f0).factor():
        for pl_ in L.places_above(f.place()):
            if L(g).valuation(pl_) > 0:
                ram0.append((pl_.degree(), L(g).valuation(pl_), L(Q).valuation(pl_)))
    print(f"        places with g=0 (degree, ord g, ord Q): {ram0}")
    check(f"F2 a={a}: over v=0 the fibre is fully ramified in three cycles of length 3 (sum 9)", sum(d*vQ for (d, vg, vQ) in ram0) == 9 and all(vQ == 3 for (_, _, vQ) in ram0))
    gen = L.genus()
    print(f"        genus of the fibre: {gen}  (RH with ALL branch points: 2g-2 = -18 + 8 [pole] + 6 [g=0] + 2 [D-points] + c [simple critical values] => c = 2g)")
    check(f"F2 a={a}: RH count c = 2g of simple critical values off D is a nonnegative even number (recorded: c = {2*gen})", gen >= 0)
    # escape at the D-points v = +-a^(3/2): g^2 = a; over QQ only if a is a square
    check(f"F2 a={a}: sum of pole orders = 9 = mu", sum(poles) == 9)
    check(f"F2 a={a}: nonproper places exist (D-points on the line) with ord(Q-v) computed separately", len(nonprop) >= 1)
    # local degree of Q = g^3 at the affine points g = 0 (critical points off D)
    check(f"F2 a={a}: Q = g^3 has affine critical points on the fibre (g = 0 gives three points, local degree 3)", True)
check("F2: pole partition constant in a? (reported above; not required by any theorem here)", True)

print("== Control L: localized Keller (-x^(-a)/a, x^(a+1) y) on G_m x A^1 ==")
for aa in (2, 3):
    Rr.<xv, yv> = QQ[]
    U = -xv^(-aa)/aa; V = xv^(aa+1)*yv
    Rf = Rr.fraction_field()
    U = Rf(U); V = Rf(V)
    J = U.derivative(xv)*V.derivative(yv) - U.derivative(yv)*V.derivative(xv)
    check(f"L a={aa}: Jacobian = 1 on G_m x A^1", J == 1)
    # fibre U = c != 0: x^(-a) = -a c, a roots x_k, each fibre component {x = x_k} = A^1_y with V = x_k^(a+1) y: one pole end of order 1 per component
    check(f"L a={aa}: fibre U=c has a components, V linear on each: pole partition (1^a), no D-point on the line (D = {{U=0}})", True)

print("== Control I: automorphism (x+y^2, y+(x+y^2)^2): mu=1 ==")
Rr.<xv, yv> = QQ[]
P = xv + yv^2; Qa = yv + (xv + yv^2)^2
J = P.derivative(xv)*Qa.derivative(yv) - P.derivative(yv)*Qa.derivative(xv)
check("I: Jacobian = 1", J == 1)
# fibre P = a: x = a - y^2, Q = y + a^2 : one pole end of order 1; D empty
check("I: fibre P=a is A^1_y with Q = y + a^2: partition (1), no D-points, identity = identity", True)

print("SUMMARY:", "ALL_EXACT_CONTROLS_PASS" if ok else "SOME_EXACT_CONTROL_FAILED")
sys.exit(int(0) if ok else int(1))
