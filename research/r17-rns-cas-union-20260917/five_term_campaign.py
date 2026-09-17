"""Five-lower-term three-parameter mate campaign plus 985 reconciliation.

Family (tier-a geometry, u,v,r,s=(2,3;2,3), H=x^4*y^6):
    P = x^4*y^6 + x + y + c*m1 + d*m2 + e*m3
with (m1,m2,m3) from the six committed four-term monomials, all C(6,3)=20
ordered triples. Q rectangle [0,6]x[0,9] minus its constant, J(P,Q)=1.

Prediction (frozen before the run): every case returns the unit source ideal
over Q[c,d,e], giving an exact polynomial dual w(c,d,e) with
w^T M = 0, w^T e = 1, excluding every complex (c,d,e), zero strata retained.
Falsifier: PARAMETER_STRATA_REMAIN, timeout, or a verified witness mate.

This script also reconciles the committed 985-family result from the tier
manifests on disk: recount, per-tier counts, and a stable aggregate hash.
"""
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

x, y, c, d, e = S.symbols("x y c d e")
MONOMIALS = [(1, 1), (2, 3), (3, 2), (1, 4), (4, 5), (3, 6)]
TRIPLES = list(combinations(MONOMIALS, 3))
PARAMS = (2, 3, 2, 3)


def model(index):
    u, v, r, s = PARAMS
    m1, m2, m3 = TRIPLES[index]
    terms = [(r * u, r * v, "1"), (1, 0, "1"), (0, 1, "1"),
             (*m1, "c"), (*m2, "d"), (*m3, "e")]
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


def source(index):
    _, basis, rows, entries = model(index)
    lines = ["ring R=0,(c,d,e),dp;", "short=0;",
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
    terms, basis, rows, _ = model(index)
    P = sum(S.sympify(coefficient, locals={"c": c, "d": d, "e": e}) * x**a * y**b
            for a, b, coefficient in terms)
    block = text.split("DUAL_BEGIN\n", 1)[1].split("DUAL_END", 1)[0]
    weights = {}
    for line in block.strip().splitlines():
        number, polynomial = line.split(":", 1)
        if not re.fullmatch(r"[0-9cde+*/^() .-]+", polynomial):
            raise ValueError(polynomial)
        weights[int(number)] = S.Poly(
            S.sympify(polynomial.replace("^", "**"), locals={"c": c, "d": d, "e": e}),
            c, d, e, domain=S.QQ).as_expr()
    if set(weights) != set(range(len(rows))) or weights[0] != 1:
        raise AssertionError("Incomplete or unnormalized dual")
    row_index = {exponent: i for i, exponent in enumerate(rows)}
    for k, l in basis:
        Q = x**k * y**l
        native = S.Poly(S.diff(P, x) * S.diff(Q, y) - S.diff(P, y) * S.diff(Q, x), x, y)
        residual = sum(weights[row_index[exponent]] * coefficient
                       for exponent, coefficient in native.terms())
        if S.expand(residual) != 0:
            raise AssertionError((index, k, l, residual))
    return {"columns_verified": len(basis),
            "dual_nonzero": sum(1 for w in weights.values() if w != 0)}


def run(index, output, timeout):
    directory = output / f"case5-{index}"
    directory.mkdir(parents=True, exist_ok=False)
    text = source(index)
    (directory / "input.sing").write_text(text)
    report = {"case": index, "monomials": [list(m) for m in TRIPLES[index]],
              "input_sha256": hashlib.sha256(text.encode()).hexdigest(),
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
            report.update(verify(index, transcript))
            report["status"] = "EXACT_ALL_CDE_NO_MATE"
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
    print(json.dumps({key: report[key] for key in ("case", "status", "seconds")}), flush=True)
    return report


def reconcile_985(packet):
    counts = {}
    for tier in ("a", "b", "c"):
        tier_dir = packet / f"tier-{tier}"
        manifest = json.loads((tier_dir / "manifest.json").read_text())
        assert manifest["tier"] == tier
        case_dirs = list(tier_dir.glob("case-*-p0"))
        if not case_dirs and (tier_dir / "cases.tar.gz").is_file():
            import tarfile
            with tarfile.open(tier_dir / "cases.tar.gz") as archive:
                members = {name for name in archive.getnames()
                           if name.endswith("result.json")}
                assert len(members) == len(manifest["cases"]), (tier, len(members))
                statuses = set()
                for item in manifest["cases"]:
                    text = archive.extractfile(
                        f"./case-{tier}{item['case']}-p0/result.json").read().decode()
                    result = json.loads(text)
                    assert result["input_sha256"] == item["input_sha256"]
                    statuses.add(result["status"])
            assert statuses == {"EXACT_ALL_CD_NO_MATE"}, (tier, statuses)
            counts[tier] = len(manifest["cases"])
            continue
        assert len(case_dirs) == len(manifest["cases"]), (tier, len(case_dirs))
        statuses = set()
        for item in manifest["cases"]:
            result = json.loads(
                (tier_dir / f"case-{tier}{item['case']}-p0" / "result.json").read_text())
            assert result["input_sha256"] == item["input_sha256"]
            statuses.add(result["status"])
        assert statuses == {"EXACT_ALL_CD_NO_MATE"}, (tier, statuses)
        counts[tier] = len(manifest["cases"])
    aggregate = json.dumps(counts, sort_keys=True).encode()
    return counts, hashlib.sha256(aggregate).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--packet", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    counts, digest = reconcile_985(args.packet)
    print(f"985 reconciliation: {counts}, aggregate sha256 {digest[:16]}...", flush=True)
    assert sum(counts.values()) == 985
    args.output.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        reports = list(pool.map(lambda i: run(i, args.output, args.timeout),
                                range(len(TRIPLES))))
    manifest = {"terminal": "OPEN",
                "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                "reconciliation_985": {"counts": counts, "aggregate_sha256": digest},
                "cases": [{k: v for k, v in r.items()} for r in reports]}
    (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    statuses = {r["status"] for r in reports}
    print("five-term statuses:", {s: sum(1 for r in reports if r["status"] == s)
                                  for s in statuses}, flush=True)
    if statuses - {"EXACT_ALL_CDE_NO_MATE", "PARAMETER_STRATA_REMAIN", "TIMEOUT"}:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
