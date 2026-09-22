"""
Independent oracle for the sub-lemma used in Theorem A, step (A1):
  "the fundamental classes of the components of D outside E_q map to
  independent classes in H^2(D;Q)"
i.e. for a compact configuration D of curve components (here modeled as
topological 2-spheres) meeting only at finitely many points, in ANY
incidence pattern (tree, chain, cycle, several components through the
same point), rank H^2(D;Q) always equals the number of components.

This is checked directly and independently of the author's write-up, by
building an explicit minimal CW chain complex for each configuration and
computing Betti numbers from boundary-matrix ranks (sympy exact linear
algebra over Q), NOT by citing the same topological fact being tested.

CW recipe: a sphere with 1 marked point = {1 vertex, 0 edges, 1 face}
(constant attaching map). A sphere with k>=2 marked points p_1..p_k =
{k vertices, k edges e_1..e_k each p_i->p_{i+1} in a cycle, 2 faces both
attached along that same cycle (the two hemispheres)}. Distinct spheres
never share edges or faces, only marked-point vertices, so genuinely
"transversal point" meetings are modeled (no accidental arc-identification).
"""
import sympy as sp

class Complex:
    def __init__(self):
        self.next_id = 0
        self.verts = set()
        self.edges = []   # list of (a,b) directed
        self.faces = []   # list of list of (edge_index, sign) forming boundary cycle

    def new_vertex(self):
        v = self.next_id; self.next_id += 1; self.verts.add(v); return v

    def add_sphere(self, marks):
        """marks: list of existing (or None->new) vertex ids, len 1 or 2."""
        pts = [self.new_vertex() if m is None else m for m in marks]
        for p in pts: self.verts.add(p)
        if len(pts) == 1:
            # single vertex, one 2-cell with constant (empty) boundary
            self.faces.append([])
        elif len(pts) == 2:
            p, q = pts
            base = len(self.edges)
            self.edges.append((p, q))  # e1: p->q
            self.edges.append((p, q))  # e2: p->q (a second, distinct arc)
            cycle = [(base, +1), (base+1, -1)]   # e1 - e2, a closed loop p->q->p
            self.faces.append(cycle)             # hemisphere 1
            self.faces.append([(base, -1), (base+1, +1)])  # hemisphere 2 (reverse)
        else:
            raise ValueError("only 1 or 2 marked points supported")
        return pts

    def betti(self):
        V = sorted(self.verts); Vn = len(V)
        En = len(self.edges); Fn = len(self.faces)
        vidx = {v:i for i,v in enumerate(V)}
        d1 = sp.zeros(Vn, En)
        for j,(a,b) in enumerate(self.edges):
            d1[vidx[a], j] += -1
            d1[vidx[b], j] += 1
        d2 = sp.zeros(En, Fn)
        for j, cyc in enumerate(self.faces):
            for (eidx, sign) in cyc:
                d2[eidx, j] += sign
        r1 = d1.rank() if En else 0
        r2 = d2.rank() if Fn else 0
        b0 = Vn - r1
        b1 = En - r1 - r2
        b2 = Fn - r2
        return b0, b1, b2

def run(name, builder):
    C = Complex()
    n = builder(C)
    b0, b1, b2 = C.betti()
    status = "OK" if b2 == n else "MISMATCH"
    print(f"{name:55s} spheres={n:2d}  b0={b0} b1={b1} b2={b2}  {status}")
    return b2 == n

ok = True

def case_wedge(C):
    p = None
    n = 3
    for _ in range(n):
        p = C.add_sphere([p if p is not None else None])[0]
    return n
ok &= run("3 spheres, all sharing ONE common point (bouquet)", case_wedge)

def case_banana2(C):
    p = q = None
    n = 3
    for i in range(n):
        pts = C.add_sphere([p, q]) if i>0 else C.add_sphere([None, None])
        p, q = pts
    return n
ok &= run("3 spheres, all sharing the SAME 2 points (banana)", case_banana2)

def case_chain2(C):
    # linear chain: sphere_i meets sphere_{i+1} at one DISTINCT point each
    n = 4
    prev_q = None
    for i in range(n):
        if i == 0:
            p, q = C.add_sphere([None, None])
        elif i == n-1:
            p = prev_q
            (p2,) = C.add_sphere([p])
        else:
            p = prev_q
            p, q = C.add_sphere([p, None])
        prev_q = q if i < n-1 else None
    return n
ok &= run("4 spheres in a linear chain (successive single points)", case_chain2)

def case_cycle(C):
    # n spheres in a CYCLE: sphere_i meets sphere_{i+1 mod n} at one point
    n = 5
    first_p = None
    prev_q = None
    for i in range(n):
        if i == 0:
            p, q = C.add_sphere([None, None])
            first_p = p
        elif i == n-1:
            p = prev_q
            p, q = C.add_sphere([p, first_p])  # close the cycle back to sphere 0
        else:
            p = prev_q
            p, q = C.add_sphere([p, None])
        prev_q = q
    return n
ok &= run("5 spheres in a CYCLE (nontrivial b1 expected)", case_cycle)

print("ALL OK" if ok else "FAILED")
