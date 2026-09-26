"""Write nmod_mpoly systems to Singular and read back std/dim/Rabinowitsch."""
import subprocess, os, tempfile

def poly_str(f, nv):
    parts = []
    for mon, c in f.to_dict().items():
        c = int(c)
        fac = [str(c)]
        for i, e in enumerate(mon):
            if e:
                fac.append("v(%d)" % (i + 1) if e == 1 else "v(%d)^%d" % (i + 1, e))
        parts.append("*".join(fac))
    return "+".join(parts) if parts else "0"

def run_singular(script, timeout=110):
    fd, path = tempfile.mkstemp(suffix=".sing")
    with os.fdopen(fd, "w") as fh:
        fh.write(script + "\nquit;\n")
    try:
        out = subprocess.run(["Singular", "-q", path], capture_output=True,
                             text=True, timeout=timeout)
        return out.stdout
    except subprocess.TimeoutExpired:
        return "TIMEOUT"
    finally:
        os.unlink(path)

def analyse(eqs, jpoly, nv, p, extra=""):
    """dim of V(eqs) (affine, all nv vars) and whether V(eqs) meets J != 0."""
    I = ",".join(poly_str(f, nv) for f in eqs) or "0"
    J = poly_str(jpoly, nv) if jpoly is not None else "0"
    s = ("option(redSB); ring R = %d, (v(1..%d), w), dp;\n" % (p, nv) +
         "ideal I = %s;\n" % I +
         "ideal G = std(I); print(\"DIM \" + string(dim(G) - 1));\n" +
         "ideal K = G, (%s)*w - 1; K = std(K);\n" % J +
         "print(\"JNZ \" + string((size(K) == 1) and (K[1] == 1)));\n" +
         "print(\"JDIM \" + string(dim(K)));\n" + extra)
    out = run_singular(s)
    res = {}
    for line in out.splitlines():
        for key in ("DIM", "JNZ", "JDIM"):
            if line.startswith(key + " "):
                res[key] = line.split()[1]
    res["raw"] = out if not res else ""
    return res
