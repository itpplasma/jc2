"""Exact direct-substitution falsification aids, not an all-degree proof.

Field QQ; source variables x,y; Laurent variable t; residue variable c.
All negative Laurent coefficients are imposed in each finite degree box.
No localization, saturation, floating point, or external service is used.
"""
import json
import sympy as s

x, y, t, c = s.symbols("x y t c")
H = y**2 * (y + x)**2 - x
L = x * y**2 * (y + 1)**2
box = [(i, j) for j in range(9) for i in range(5)]


def laurent(expr):
    """Independent direct Laurent expansion, keyed by (t exponent,c degree)."""
    result = {}
    for term in s.Add.make_args(s.expand(expr)):
        powers = term.as_powers_dict()
        e, k = int(powers.get(t, 0)), int(powers.get(c, 0))
        coefficient = s.cancel(term / (t**e * c**k))
        assert coefficient.is_Rational
        result[e, k] = result.get((e, k), 0) + coefficient
    return {key: value for key, value in result.items() if value != 0}


def val(expr):
    data = laurent(expr)
    return min(e for e, _ in data) if data else s.oo


def residue(expr):
    data = laurent(expr)
    assert all(e >= 0 for e, _ in data)
    return s.expand(sum(v * c**k for (e, k), v in data.items() if e == 0))


def centers(d):
    return [-t, t, -t**(-2*d) - t, -t**(-2*d) + t]


def pull(f, a, radius=3):
    return s.expand(f.subs({x: t**-2, y: a + t**radius*c}, simultaneous=True))


def kernel_for(disks):
    columns = []
    for i, j in box:
        col = {}
        for label, (a, radius) in enumerate(disks):
            for (e, k), coefficient in laurent(pull(x**i*y**j, a, radius)).items():
                if e < 0:
                    col[label, e, k] = coefficient
        columns.append(col)
    rows = sorted(set().union(*(set(col) for col in columns)))
    matrix = s.Matrix([[col.get(row, 0) for col in columns] for row in rows])
    kernel = matrix.nullspace()
    return matrix, kernel


def vector(f):
    poly = s.Poly(s.expand(f), x, y)
    assert all(i <= 4 and j <= 8 for (i, j), _ in poly.terms())
    return s.Matrix([poly.coeff_monomial(x**i*y**j) for i, j in box])


report = {"field": "QQ", "box": {"deg_x_max": 4, "deg_y_max": 8},
          "source_kernel_controls": [], "scope": "bounded exact controls only"}

# Independent coefficient kernels verify the predicted *rings* in this box.
for d, expected_basis in [(1, [s.Integer(1), H, H**2]), (2, [s.Integer(1)])]:
    disks = [(a, 3) for a in centers(d)]
    matrix, kernel = kernel_for(disks)
    expected = s.Matrix.hstack(*(vector(f) for f in expected_basis))
    assert matrix * expected == s.zeros(matrix.rows, expected.cols)
    assert expected.rank() == len(expected_basis) == len(kernel)
    report["source_kernel_controls"].append({
        "d": d, "negative_coefficient_equations": matrix.rows,
        "kernel_dimension": len(kernel), "basis": [str(f) for f in expected_basis]})

# Exact equality control, including all four deck labels.
B = -1 + t**2*c
assert s.expand(pull(H, -t) - (-2*c+t**2*c**2+2*t*B**3+t**4*B**4)) == 0
assert s.expand(pull(H, -t**-2-t) - (-2*c+t**2*c**2-2*t*B**3+t**4*B**4)) == 0
equality_residues = [str(residue(pull(H, a))) for a in centers(1)]
assert equality_residues == ["-2*c", "2*c", "-2*c", "2*c"]
assert s.det(s.Matrix([H**2, H**3]).jacobian([x, y])) == 0
report["equality_residues"] = equality_residues

# Each orbit separately has two algebraically independent regular polynomials.
individual = []
for d in range(3):
    for orbit in range(2):
        z = y + orbit*x**d
        key = x**2*z**2 - x
        determinant = s.factor(s.det(s.Matrix([z, key]).jacobian([x, y])))
        assert determinant != 0
        for a in centers(d)[2*orbit:2*orbit+2]:
            assert val(pull(z, a)) == 1
            assert val(pull(key, a)) == 0
        individual.append({"d": d, "orbit": orbit+1, "jacobian": str(determinant)})
report["separate_orbit_independence"] = individual

# The d=0 mutation has genuine common transcendence degree two.
for a in centers(0):
    assert val(pull(y, a)) >= 0 and val(pull(L, a)) >= 0
positive_det = s.factor(s.det(s.Matrix([y, L]).jacobian([x, y])))
assert positive_det == -y**2*(y+1)**2
report["positive_common_control"] = {"polynomials": [str(y), str(L)],
                                     "jacobian": str(positive_det)}

# Direct Gauss values of linear root factors, with an independently fixed matrix.
capacity_controls = []
for d in range(3):
    roots = centers(d)
    measured = s.Matrix([[val(a+t**3*c-r) for a in roots] for r in roots])
    expected = s.Matrix([[3,1,-2*d,-2*d], [1,3,-2*d,-2*d],
                         [-2*d,-2*d,3,1], [-2*d,-2*d,1,3]])
    assert measured == expected
    assert [sum(measured[:, j])/4 for j in range(4)] == [1-d]*4
    capacity_controls.append({"d": d, "individual_capacity": 2,
                              "joint_capacity_min": 1-d})
report["capacity_controls"] = capacity_controls

# A larger disk, two contained subdisks, an identical marked disk, and a far disk.
nested = [(s.Integer(0),1), (t,3), (t+t**2,4), (s.Integer(0),1), (t**-2,2)]
root_probes = [a for a, _ in nested] + [t+t**2+t**4, t**-3, 2*t**-2,
                                      t+t**3, t+t**2+t**3, t**4]
potentials = [sum(val(a+t**n*c-r) for a,n in nested)/5 for r in root_probes]
assert max(potentials) == s.Rational(6,5)
assert potentials[0] == s.Rational(2,5)
assert potentials[2] == potentials[5] == s.Rational(6,5)
for r in root_probes:
    outer, inner = val(t*c-r), val(t+t**3*c-r)
    assert outer <= inner
report["nested_duplicate_control"] = {
    "disks": [[str(a),n] for a,n in nested],
    "probe_count": len(root_probes), "max_direct_potential": "6/5",
    "outer_center_potential": "2/5", "containment_direction": "G_outer <= G_inner"}

# A cover expression regular in only one conjugate cannot be used as source F.
cover = t**-3*y+t**-2
assert val(pull(cover, -t)) == 0
assert val(pull(cover, t)) == -2
assert val(t**-3) == -3  # 3 > single-orbit capacity 2 at degree one.
report["non_source_mutation"] = {"expression": str(cover),
                                "two_conjugate_values": [0,-2]}
report["status"] = "PASS"
print(json.dumps(report, indent=2))
