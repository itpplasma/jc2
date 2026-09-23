"""msolve backend over GF(p) for flint nmod_mpoly systems.

gb(eqs, ne, ctx, names, p) computes the reduced grevlex Groebner basis of
  <eqs> + <w_i * h_i - 1 : h_i in ne>   (Rabinowitsch, w_i eliminated first)
with msolve and returns
  ('one',)            1 in the ideal: V(eqs) \\ V(prod ne) is EMPTY over GF(p)-bar
  ('gb', [polys])     elimination-ideal elements (no w), as polys of ctx
  ('timeout',) / ('error', msg)
Variables are renamed v0.. / w0.. for msolve; only variables that occur are sent.
"""
import os, re, subprocess, tempfile

MSOLVE = os.environ.get("MSOLVE", "msolve")
THREADS = int(os.environ.get("MSOLVE_THREADS", "1"))


def used_vars(polys, nvars):
    s = set()
    for f in polys:
        for i, d in enumerate(f.degrees()):
            if d:
                s.add(i)
    return sorted(s)


def _poly_str(f, idx_name):
    parts = []
    for mon, c in f.to_dict().items():
        fac = [str(int(c))]
        for i, e in enumerate(mon):
            if e:
                fac.append("%s^%d" % (idx_name[i], e) if e > 1 else idx_name[i])
        parts.append("*".join(fac))
    return "+".join(parts) if parts else "0"


_TERM = re.compile(r"([+-]?)\s*([^+-]+)")


def _parse_poly(s, name_pos, nv, p):
    """msolve output polynomial -> dict exponent-tuple -> coeff (mod p)."""
    d = {}
    for sign, body in _TERM.findall(s.replace(" ", "")):
        fac = body.split("*")
        c = 1
        e = [0] * nv
        for t in fac:
            if not t:
                continue
            if "^" in t:
                v, k = t.split("^")
                k = int(k)
            else:
                v, k = t, 1
            if v in name_pos:
                if name_pos[v] is None:
                    return None        # contains an eliminated w
                e[name_pos[v]] += k
            else:
                c = c * int(v) % p
        if sign == "-":
            c = -c % p
        key = tuple(e)
        d[key] = (d.get(key, 0) + c) % p
    return {k: v for k, v in d.items() if v}


def gb(eqs, ne, ctx, p, timeout=600, want_gb=True):
    eqs = [f for f in eqs if not f.is_zero()]
    if not eqs:
        return ('gb', [])
    nv = ctx.nvars()
    uv = used_vars(eqs + list(ne), nv)
    idx_name = {i: "v%d" % k for k, i in enumerate(uv)}
    wn = ["w%d" % k for k in range(len(ne))]
    lines = [",".join(wn + [idx_name[i] for i in uv]), str(p)]
    polys = [_poly_str(f, idx_name) for f in eqs]
    for k, h in enumerate(ne):
        polys.append("%s*(%s)-1" % (wn[k], _poly_str(h, idx_name)))
    body = ",\n".join(polys)
    fd, path = tempfile.mkstemp(suffix=".ms", dir=os.environ.get("TMPDIR", "/tmp"))
    out = path + ".out"
    try:
        with os.fdopen(fd, "w") as fh:
            fh.write("\n".join(lines) + "\n" + body + "\n")
        cmd = [MSOLVE, "-f", path, "-o", out, "-g", "2" if want_gb else "1",
               "-t", str(THREADS)]
        if ne:
            cmd += ["-e", str(len(ne))]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return ('timeout',)
        if not os.path.exists(out):
            return ('error', (r.stderr or r.stdout)[-300:])
        txt = open(out).read()
    finally:
        for f in (path, out):
            try:
                os.unlink(f)
            except OSError:
                pass
    m = re.search(r"\[(.*)\]", txt, re.S)
    if not m:
        return ('error', txt[-300:])
    items = [x.strip() for x in m.group(1).split(",\n") if x.strip()]
    if len(items) == 1 and items[0] in ("1", "1*1"):
        return ('one',)
    if not want_gb:
        return ('gb', [])
    name_pos = {idx_name[i]: i for i in uv}
    for w in wn:
        name_pos[w] = None
    res = []
    for it in items:
        d = _parse_poly(it, name_pos, nv, p)
        if d is None:
            continue
        if d:
            res.append(ctx.from_dict(d))
    return ('gb', res)
