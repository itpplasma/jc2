"""Shared lattice-polygon utilities for the two-line sector Newton-polygon analysis.

Conventions
-----------
A lattice polygon is a tuple of integer vertex pairs in counterclockwise order.
`hull(points)` returns the convex hull vertices (ccw, no collinear points).

For a polynomial P with support S, the Newton polygon of P-c (generic c) is
Delta = conv(S | {(0,0)}).

Places at infinity of the affine curve {P=c} in A^2 correspond to the edges of
Delta whose OUTER normal u=(u1,u2) satisfies u1>0 or u2>0 (set S_inf).  Edges
with outer normal (0,-1) or (-1,0) are the coordinate-axis edges: they carry the
points of the curve with y=0 resp. x=0, which are affine, not at infinity.

E(Delta)  = number of such edges     -> lower bound for the number of places
L(Delta)  = sum of their lattice lengths -> upper bound for the number of places
I(Delta)  = interior lattice points   -> upper bound for the genus
"""
from math import gcd
from itertools import combinations


def hull(pts):
    pts = sorted(set(map(tuple, pts)))
    if len(pts) <= 2:
        return tuple(pts)

    def cross(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])

    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return tuple(lower[:-1] + upper[:-1])


def area2(poly):
    """Twice the (positive) area."""
    s = 0
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i+1) % n]
        s += x1*y2 - x2*y1
    return abs(s)


def boundary_points(poly):
    n = len(poly)
    return sum(gcd(abs(poly[(i+1) % n][0]-poly[i][0]),
                   abs(poly[(i+1) % n][1]-poly[i][1])) for i in range(n))


def interior_points(poly):
    """Pick: A = I + B/2 - 1  =>  I = (2A - B + 2)/2."""
    if len(poly) < 3:
        return 0
    return (area2(poly) - boundary_points(poly) + 2) // 2


def edges_with_data(poly):
    """Yield (P, Q, primitive_dir, lattice_len, outer_normal) for each edge, ccw."""
    n = len(poly)
    out = []
    for i in range(n):
        a = poly[i]
        b = poly[(i+1) % n]
        dx, dy = b[0]-a[0], b[1]-a[1]
        g = gcd(abs(dx), abs(dy))
        px, py = dx//g, dy//g
        # ccw traversal -> outer normal is the direction obtained by rotating the
        # edge direction by -90 degrees: (px,py) -> (py,-px)
        out.append((a, b, (px, py), g, (py, -px)))
    return out


def infinity_edges(poly):
    """Edges whose outer normal u has u1>0 or u2>0."""
    return [e for e in edges_with_data(poly) if e[4][0] > 0 or e[4][1] > 0]


def E_of(poly):
    return len(infinity_edges(poly))


def L_of(poly):
    return sum(e[3] for e in infinity_edges(poly))
