"""Exact finite-field oracle for C/37's counts, not an orbit-image proof.

Run: sage research/frontier-global-20260920/C/check_hermitian_euler.py
"""
from itertools import product
from sage.all import GF, matrix, vector, VectorSpace


def check(s):
    field = GF(s*s, name="u")
    lam = field.multiplicative_generator() ** (s-1)
    assert lam != 1 and lam ** (s+1) == 1
    elems = list(field)
    zero = (field(0),)*3

    def norm(v):
        return sum((x ** (s+1) for x in v), field(0))

    def reflect(v):
        return (v[0], v[1], lam*v[2])

    def project(v):
        first = next(x for x in v if x)
        return tuple(x/first for x in v)

    vectors = [v for v in product(elems, repeat=3) if v != zero]
    iso = [v for v in vectors if norm(v) == 0]
    unit = [v for v in vectors if norm(v) == 1]
    iso_p = {project(v) for v in iso}
    aniso_p = {project(v) for v in vectors if norm(v) != 0}
    vector_fixed = lambda rows: sum(reflect(v) == v for v in rows)
    project_fixed = lambda rows: sum(project(reflect(v)) == v for v in rows)
    actual = (
        (len(unit), vector_fixed(unit)),
        (len(iso), vector_fixed(iso)),
        (len(iso_p), project_fixed(iso_p)),
        (len(aniso_p), project_fixed(aniso_p)),
    )
    expected = (
        (s*s*(s**3+1), s*(s*s-1)),
        ((s**3+1)*(s*s-1), (s+1)*(s*s-1)),
        (s**3+1, s+1),
        (s*s*(s*s-s+1), s*s-s+1),
    )
    assert actual == expected, (s, actual, expected)
    # Mutation control: vector-fixed and projective-fixed eigenlines differ.
    exceptional = (field(0), field(0), field(1))
    assert reflect(exceptional) != exceptional
    assert project(reflect(exceptional)) == exceptional
    assert project_fixed(aniso_p) != s*s-s
    margins = tuple(size-3*fixed for size, fixed in actual)
    assert margins[0] > 1 and margins[3] > 1
    assert (margins[1] > 1 and margins[2] > 1) == (s >= 3)
    print(f"s={s}: counts={actual}; Euler margins={margins}; PASS")


for s in (2, 3, 4, 5):
    check(s)


def check_small_field_rows():
    field = GF(4, name="w")
    w = field.gen()
    mats = [matrix(field, rows) for rows in (
        [[w,1,0],[0,1,0],[0,0,1]],
        [[1,0,0],[w,w,1],[0,0,1]],
        [[1,0,0],[0,1,0],[0,w,w]],
    )]
    h_col = matrix(field, [[1,w,0],[w*w,1,w],[0,w*w,1]])
    h_row = h_col.inverse()
    star = lambda a: a.apply_map(lambda x: x*x).transpose()
    assert h_col.det() == 1
    assert all(a*h_row*star(a) == h_row for a in mats)
    assert mats[0]*mats[1]*mats[0] == mats[1]*mats[0]*mats[1]
    assert mats[1]*mats[2]*mats[1] == mats[2]*mats[1]*mats[2]
    assert mats[0]*mats[2] == mats[2]*mats[0]
    norm = lambda v: (v*h_row).dot_product(vector(field, [x*x for x in v]))
    project = lambda v: tuple(v/next(x for x in v if x))
    iso = [v for v in VectorSpace(field,3) if v and norm(v) == 0]
    points = sorted({project(v) for v in iso})
    assert len(iso) == 27 and len(points) == 9
    perms = [tuple(points.index(project(vector(field,p)*a)) for p in points)
             for a in mats]
    aff = list(product(range(3), repeat=2))
    funcs = [lambda x,y:(x,(y+x)%3), lambda x,y:((x-y)%3,y),
             lambda x,y:(x,(y+x-1)%3)]
    targets = [tuple(aff.index(f(*p)) for p in aff) for f in funcs]
    # Independently search the nine possible images of one base point.
    certificates = []
    for seed in range(9):
        assignment, todo, ok = {0:seed}, [0], True
        while todo and ok:
            x = todo.pop()
            for p,q in zip(perms, targets):
                y,z = p[x],q[assignment[x]]
                if y in assignment and assignment[y] != z:
                    ok = False
                    break
                if y not in assignment:
                    assignment[y] = z
                    todo.append(y)
        if ok and len(assignment) == len(set(assignment.values())) == 9:
            certificates.append(tuple(assignment[i] for i in range(9)))
    assert certificates
    cert = certificates[0]
    verifies = lambda c: all(c[p[i]] == q[c[i]]
                            for p,q in zip(perms,targets) for i in range(9))
    assert verifies(cert)
    mutated = list(cert)
    mutated[0], mutated[1] = mutated[1], mutated[0]
    assert not verifies(mutated)
    print(f"F4 right-row certificate={cert}; all 27 identities PASS")


check_small_field_rows()


def check_split(q):
    field = GF(q, name="z")
    lam = field.multiplicative_generator()
    assert lam != 1
    project = lambda v: tuple(v/next(x for x in v if x))
    points = {project(v) for v in VectorSpace(field,3) if v}
    fixed = sum(project(vector(field,[v[0],v[1],lam*v[2]])) == v
                for v in points)
    assert len(points) == q*q+q+1 and fixed == q+2
    assert len(points)-3*fixed == q*q-2*q-5 > 1
    print(f"split q={q}: projective size={len(points)}, fixed={fixed}; PASS")


for q in (4, 5, 7):
    check_split(q)
