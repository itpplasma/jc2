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

x, y, c, d = S.symbols("x y c d")

PARAMETERS = {
    "a": (2, 3, 2, 3),
    "b": (1, 2, 2, 3),
    "c": (3, 2, 2, 3),
}


def interior(u, v):
    r, s = 2, 3
    monomials = [(i, j) for i in range(r * u + 1) for j in range(r * v + 1)]
    excluded = {(r * u, r * v), (1, 0), (0, 1), (0, 0)}
    return sorted(set(monomials) - excluded)


def all_cases():
    cases = []
    for tag, (u, v, r, s) in PARAMETERS.items():
        monomials = interior(u, v)
        for index, (first, second) in enumerate(combinations(monomials, 2)):
            cases.append((tag, index, (u, v, r, s), first, second))
    return cases


cases = []


def make_case(tag, index):
    u, v, r, s = PARAMETERS[tag]
    first, second = all_cases_map[(tag, index)]
    return (u, v, r, s, first, second)


all_cases_map = {
    (tag, index): (first, second)
    for tag, (u, v, r, s) in PARAMETERS.items()
    for index, (first, second) in enumerate(combinations(interior(u, v), 2))
}


def model(tag, index):
    u, v, r, s = PARAMETERS[tag]
    first, second = all_cases_map[(tag, index)]
    terms = [(r * u, r * v, "1"), (1, 0, "1"), (0, 1, "1"),
             (*first, "c"), (*second, "d")]
    basis = [(a, b) for a in range(s * u + 1) for b in range(s * v + 1)
             if (a, b) != (0, 0)]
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


def source(tag, index, prime=0):
    terms, basis, rows, entries = model(tag, index)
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


def verify(tag, index, text):
    terms, basis, rows, entries = model(tag, index)
    u, v, r, s = PARAMETERS[tag]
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
            raise AssertionError((tag, index, k, l, residual))
    return {"columns_verified": len(basis),
            "dual_nonzero": sum(1 for w in weights.values() if w != 0)}


def run(task, output, timeout):
    tag, index, prime = task
    directory = output / f"case-{tag}{index}-p{prime}"
    directory.mkdir(parents=True, exist_ok=False)
    u, v, r, s = PARAMETERS[tag]
    text = source(tag, index, prime)
    (directory / "input.sing").write_text(text)
    report = {"tag": tag, "case": index, "parameters": PARAMETERS[tag],
              "monomials": [list(all_cases_map[(tag, index)][0]),
                            list(all_cases_map[(tag, index)][1])],
              "prime": prime,
              "input_sha256": hashlib.sha256(text.encode()).hexdigest(),
              "scope": "P=H^r+x+y+c*m1+d*m2; full Q rectangle; all c,d; J=1",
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
                report.update(verify(tag, index, transcript))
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
    print(json.dumps({key: report[key] for key in ("tag", "case", "status", "seconds")}), flush=True)
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tier", required=True, choices=sorted(PARAMETERS))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    tasks = [(args.tier, index, 0) for index in sorted(
        {i for (t, i) in all_cases_map if t == args.tier})]
    args.output.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        reports = list(pool.map(lambda t: run(t, args.output, args.timeout), tasks))
    manifest = {"terminal": "OPEN", "tier": args.tier,
                "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                "cases": [{k: v for k, v in r.items() if k != "dual"} for r in reports]}
    (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    bad = {"ERROR", "VERIFICATION_ERROR", "INCOMPLETE_OUTPUT"}
    if any(r["status"] in bad for r in reports):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
