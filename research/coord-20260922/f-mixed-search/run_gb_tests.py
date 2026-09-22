"""
Driver: reads family{1,2}_candidates.json, emits a Singular batch script
that tests the critical ideal I=(S,M1,M2,M3) for each (A,B) pair, and
reports SURVIVOR (GB=(1), i.e. F is a submersion) or REJECT (critical
point exists, F is not a submersion, so no Keller mate for this F exists).

Surface: S = z^2 - 1 - 4*x^2*w  (z=2v-1, equivalent to x^2*w=v(v-1)).
F = A(x,w) + z*B(x,w).
Sx,Sz,Sw / Fx,Fz,Fw are the partials; M1,M2,M3 are the three 2x2 minors
of the 2x3 Jacobian [[Sx,Sz,Sw],[Fx,Fz,Fw]].

Usage: python3 run_gb_tests.py family1_candidates.json family1.sing
       Singular -q family1.sing
"""
import json, sys

def mono_str(c, i, j):
    parts = [str(c) if c >= 0 else "(" + str(c) + ")"]
    if i:
        parts.append("x^%d" % i if i > 1 else "x")
    if j:
        parts.append("w^%d" % j if j > 1 else "w")
    return "*".join(parts)

def poly_str(terms):
    s = "+".join(mono_str(c, i, j) for c, i, j in terms if c != 0)
    return s if s else "0"

def emit(cands, out_path):
    lines = [
        "ring r=0,(x,z,w),dp;",
        "poly S=z^2-1-4*x^2*w;",
        "poly Sx=diff(S,x); poly Sz=diff(S,z); poly Sw=diff(S,w);",
    ]
    for idx, c in enumerate(cands):
        Astr, Bstr = poly_str(c["A"]), poly_str(c["B"])
        lines.append(f'poly A={Astr}; poly B={Bstr};')
        lines.append('poly Fx=diff(A,x)+z*diff(B,x); poly Fz=B; poly Fw=diff(A,w)+z*diff(B,w);')
        lines.append('poly M1=Sx*Fz-Sz*Fx; poly M2=Sx*Fw-Sw*Fx; poly M3=Sz*Fw-Sw*Fz;')
        lines.append('ideal I=S,M1,M2,M3; ideal G=std(I);')
        lines.append(f'if(G[1]==1){{ print("SURVIVOR {idx}"); }} else {{ print("REJECT {idx}"); }}')
    lines.append("exit;")
    open(out_path, "w").write("\n".join(lines))

if __name__ == "__main__":
    cands = json.load(open(sys.argv[1]))
    emit(cands, sys.argv[2])
    print("wrote", len(cands), "candidates to", sys.argv[2])
