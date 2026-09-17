import argparse
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time

import sympy as S

MONOMIALS = [(1, 1), (2, 3), (3, 2), (1, 4), (4, 5), (3, 6)]
PAIRS = list(combinations(MONOMIALS, 2))
x, y, c, d = S.symbols("x y c d")


def model(index):
    first, second = PAIRS[index]
    terms = [(4, 6, "1"), (1, 0, "1"), (0, 1, "1"),
             (*first, "c"), (*second, "d")]
    basis = [(a, b) for a in range(7) for b in range(10) if (a, b) != (0, 0)]
    entries = {}
    for column, (k, l) in enumerate(basis):
        for a, b, coefficient in terms:
            determinant = a * l - b * k
            if determinant:
                key = (a + k - 1, b + l - 1)
                entries.setdefault(key, {}).setdefault(column, []).append(
                    f"({determinant})*{coefficient}")
    rows = sorted(set(entries) | {(0, 0)})
    return terms, basis, rows, entries


def source(index, prime=0):
    terms, basis, rows, entries = model(index)
    lines = [f"ring R={prime},(c,d),dp;", "short=0;",
             f"matrix M[{len(rows)}][{len(basis)}];"]
    for row, exponent in enumerate(rows):
        for col, pieces in entries.get(exponent, {}).items():
            lines.append(f"M[{row+1},{col+1}]=" + "+".join(pieces) + ";")
    lines.extend([
        "module K=syz(module(transpose(M)));", "matrix KM=K;",
        "ideal F; int j;",
        "for(j=1;j<=ncols(KM);j++){F[j]=KM[1,j];}",
        'ideal G=std(F); print("SOURCE_IDEAL_BEGIN"); G; print("SOURCE_IDEAL_END");',
        "if(G[1]==1){", "matrix L=lift(F,ideal(1)); vector w=0;",
        "for(j=1;j<=nrows(L);j++){w=w+K[j]*L[j,1];}",
        'print("DUAL_BEGIN");',
        f'for(j=1;j<={len(rows)};j++){{print(string(j-1)+":"+string(w[j]));}}',
        'print("DUAL_END"); print("UNIT_SOURCE_IDEAL");',
        '}else{print("PARAMETER_STRATA_REMAIN");}', "quit;"
    ])
    return "\n".join(lines) + "\n"


def verify(index, text):
    terms, basis, rows, entries = model(index)
    P = sum(S.sympify(coefficient, locals={"c": c, "d": d}) * x**a * y**b
            for a, b, coefficient in terms)
    block = text.split("DUAL_BEGIN\n", 1)[1].split("DUAL_END", 1)[0]
    weights = {}
    for line in block.strip().splitlines():
        number, polynomial = line.split(":", 1)
        if not re.fullmatch(r"[0-9cd+*/^() .-]+", polynomial):
            raise ValueError(polynomial)
        weights[int(number)] = S.Poly(S.sympify(polynomial.replace("^", "**"),
                                               locals={"c": c, "d": d}), c, d, domain=S.QQ).as_expr()
    if set(weights) != set(range(len(rows))) or weights[0] != 1:
        raise AssertionError("Incomplete or unnormalized dual")
    row_index = {exponent: i for i, exponent in enumerate(rows)}
    for k, l in basis:
        Q = x**k * y**l
        native = S.Poly(S.diff(P, x) * S.diff(Q, y) - S.diff(P, y) * S.diff(Q, x), x, y)
        residual = sum(weights[row_index[exponent]] * coefficient
                       for exponent, coefficient in native.terms())
        if S.expand(residual) != 0:
            raise AssertionError((k, l, residual))
    return {"columns_verified": len(basis),
            "dual": [{"row": rows[i], "weight": str(w)} for i, w in weights.items() if w != 0]}


def run(index, output, timeout, prime):
    directory = output / f"case-{index}-p{prime}"
    directory.mkdir(parents=True, exist_ok=False)
    text = source(index, prime)
    (directory / "input.sing").write_text(text)
    report = {"case": index, "monomials": PAIRS[index], "prime": prime,
              "input_sha256": hashlib.sha256(text.encode()).hexdigest(),
              "scope": "P=x^4*y^6+x+y+c*m1+d*m2; Q rectangle [0,6]x[0,9]; all c,d; J=1",
              "status": "RUNNING"}
    started = time.monotonic()
    try:
        result = subprocess.run(["Singular", "-q", str(directory / "input.sing")],
                                capture_output=True, text=True, timeout=timeout)
        transcript = result.stdout + result.stderr
        (directory / "singular.out").write_text(transcript)
        report["output_sha256"] = hashlib.sha256(transcript.encode()).hexdigest()
        if result.returncode or "?" in transcript:
            report["status"] = "ERROR"
        elif "UNIT_SOURCE_IDEAL" in transcript:
            if prime:
                report["status"] = "MODULAR_UNIT_ONLY"
            else:
                report.update(verify(index, transcript))
                report["status"] = "EXACT_ALL_CD_NO_MATE"
        elif "PARAMETER_STRATA_REMAIN" in transcript:
            report["status"] = "PARAMETER_STRATA_REMAIN"
        else:
            report["status"] = "INCOMPLETE_OUTPUT"
    except subprocess.TimeoutExpired as error:
        partial = error.stdout or b""
        if isinstance(partial, bytes):
            partial = partial.decode(errors="replace")
        (directory / "singular.out").write_text(partial)
        report["status"] = "TIMEOUT"
    except Exception as error:
        report["status"] = "VERIFICATION_ERROR"
        report["error"] = str(error)
    report["seconds"] = round(time.monotonic() - started, 3)
    (directory / "result.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({key: report[key] for key in ("case", "prime", "status", "seconds")}), flush=True)
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", default="0")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--prime", type=int, default=0)
    args = parser.parse_args()
    indices = list(range(len(PAIRS))) if args.cases == "all" else [int(i) for i in args.cases.split(",")]
    if any(i < 0 or i >= len(PAIRS) for i in indices) or len(set(indices)) != len(indices):
        parser.error("Invalid or repeated cases")
    args.output.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        reports = list(pool.map(lambda i: run(i, args.output, args.timeout, args.prime), indices))
    manifest = {"terminal": "OPEN", "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                "cases": [{k: v for k, v in r.items() if k != "dual"} for r in reports]}
    (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    if any(r["status"] in ("ERROR", "VERIFICATION_ERROR", "INCOMPLETE_OUTPUT") for r in reports):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
