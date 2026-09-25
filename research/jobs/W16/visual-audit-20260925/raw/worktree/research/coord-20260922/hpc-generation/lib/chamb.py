# chamb.py -- run the reviewed chamber enumeration (R1-straight-arm/chambers.py, Theorem C transport + W2 chain test)
# on an in-memory critical-value list and seed basis (from basis.py) instead of data/ files.
import io, contextlib
import paths  # noqa: F401
import chain
from chambers import Chambers, arg_order


def labels_from_pieces(seed, ncv):
    """label of the k-th seed factor: cusp if some piece has expsum 3, fold if 1, node if all pieces are 2, else sing."""
    lab = []
    for k in range(ncv):
        es = sorted(pc["expsum"] for pc in seed["pieces"] if pc["braid"] == k)
        lab.append("cusp" if 3 in es else "fold" if 1 in es else "node" if es and set(es) == {2} else "sing")
    return lab


def make(seed):
    """Chambers object for the seed basis; the critical values are the seed's (argument order at the seed x0)."""
    C = Chambers.__new__(Chambers)
    lab = labels_from_pieces(seed, len(seed["critical_values"]))
    C.d = {"crit": [[a, b, l] for (a, b), l in zip(seed["critical_values"], lab)]}
    C.cv = [complex(a, b) for a, b, l in C.d["crit"]]
    C.seed = seed; C.n = seed["n"]
    from fractions import Fraction as Fr
    C.seed_x0 = complex(float(Fr(seed["x0re"])), float(Fr(seed["x0im"])))
    C.perm = list(range(len(C.cv)))
    assert C.perm == arg_order(C.cv, C.seed_x0), "seed order mismatch"
    C.lines()
    return C


def enumerate_all(seed):
    """complete enumeration; returns (summary dict, captured log text)."""
    C = make(seed)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        res = C.run(validate_tags=())
    clean = [c for c in res if all(i == 1 for i in res[c])]
    dirty = [c for c in res if c not in clean]
    summ = dict(lines=len(C.L), chambers=len(res), clean=len(clean), dirty=len(dirty),
                dirty_x0=[[C.state[c][2].real, C.state[c][2].imag, res[c]] for c in dirty[:50]],
                clean_x0=[[C.state[c][2].real, C.state[c][2].imag] for c in clean[:3]])
    return summ, buf.getvalue()
