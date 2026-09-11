#!/usr/bin/env python3
"""Wave-4 modular tail search: deep-tail semantics, dual-prime audit, new strata.

Successor instrument to tail_search.py (wave 3).  Still a finite-field
conjecture-mining oracle, not a characteristic-zero proof instrument.  Three
exact design changes after the wave-3 saturation:

1. Full-tail depth.  Wave 3 kept rows (orders) 1..p*beta-2 only; the two
   wave-3 modular "survivors" died at order 25 under exact replay.  Every
   wave-4 record reports the truncated model (depth p*beta-2, wave-3
   comparability) and the deep model (depth 2*p*beta-2) side by side, plus
   whether the two models classify the sample identically (model_agrees).
2. Dual primes (default 1009 and 10007; both are required to exceed
   2*p*beta+3*beta for every task so all series-recurrence denominators and
   the constant Magnus coefficients stay invertible).  Rank, defect and
   solvability are computed independently at each prime, per model depth.
   Cross-prime disagreement is recorded per record (primes_agree,
   mod_artifact), because a one-prime verdict can be a prime artifact — the
   wave-3 beta=3 controls are exactly truncated-tail artifacts of the p-
   truncated oracle, not of one prime, and the deep model is what exposes
   them; cross-prime agreement is what protects against prime artifacts.
3. Strata.  Modes dense/sparse/sparseE/zeroE keep the wave-3 sampler and
   semantics (dense/sparse/sparseE/zeroE remain byte-comparable to wave 3
   under equal seed and prime); spanE samples E in the forced span
   E = a*L + b*Pi + c*N + d*Q + e0 with Pi = [(3/8)L^2/D]_+, N = [L Pi/D]_+,
   Q = [L N/D]_+ retained (the (9,16)-type and (11,20)-type residual sectors
   where the second-quotient theorem says generic E overcounts the sector);
   enumerate3 sweeps the bounded beta=3 support box exhaustively instead of
   sampling, skipping the archived wave-3 truncated-tail control family
   D = t^3 + c t, L = t^2 + c, E = 0, which the exact characteristic-zero
   replay already classified (first omitted nonzero coefficient -7/384 at
   order 25).

A modular inconsistency is not a characteristic-zero proof; a consistent
record is only a lead.  Record keys retain the wave-3 streaming-reducer
contract (rank, rank_defect, inconsistent_rows, consistent_mod_prime,
first_nonzero_orders = truncated model at the first prime), with the deep and
second-prime data in additional keys.  No claim about full scalar
(p,q)-independent JC2 is made by anything computed here.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import random
from pathlib import Path


def receipt_path(path):
    if path.suffix == ".gz":
        path = path.with_suffix("")
    return path.with_suffix(".receipt.json")


def add(a, b, prime):
    out = [0] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = ((a[i] if i < len(a) else 0) +
                  (b[i] if i < len(b) else 0)) % prime
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def mul(a, b, prime):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] = (out[i + j] + x * y) % prime
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def power(a, exponent, prime):
    out = [1]
    while exponent:
        if exponent & 1:
            out = mul(out, a, prime)
        a = mul(a, a)
        exponent >>= 1
    return out


def scale(a, factor, prime):
    return [(x * factor) % prime for x in a]


def polydivmod(numerator, denominator, prime):
    """Exact quotient by the monic-normalised denominator, mod prime."""
    lead = denominator[-1]
    inv = pow(lead, -1, prime)
    den = scale(denominator, inv, prime)
    num = numerator[:]
    dn = len(den) - 1
    quotient = [0] * max(len(num) - dn, 0)
    while len(num) - 1 >= dn and any(num):
        shift = len(num) - 1 - dn
        factor = num[-1]
        for j in range(dn + 1):
            num[shift + j] = (num[shift + j] - factor * den[j]) % prime
        quotient[shift] = factor
        while len(num) > 1 and num[-1] == 0:
            num.pop()
    while len(quotient) > 1 and quotient[-1] == 0:
        quotient.pop()
    return quotient


def series(A, numerator, denominator, K, prime):
    """Coefficients of A**(numerator/denominator) at t^-1..t^-K at infinity.

    Identical bicornial recurrence to wave 3; the recurrence is verified
    against an independent characteristic-zero series path by
    check_w4_oracle.py before any campaign trusts it.
    """
    degree = len(A) - 1
    b = [0] * (K + 1)
    for j in range(1, min(K, degree) + 1):
        b[j] = A[degree - j] % prime
    exponent = numerator * pow(denominator, -1, prime) % prime
    out = [0] * (K + 1)
    out[0] = 1
    for k in range(1, K + 1):
        total = 0
        for j in range(1, min(k, degree) + 1):
            total += (((exponent + 1) * j - k) % prime) * b[j] * out[k - j]
        out[k] = total * pow(k, -1, prime) % prime
    return out


def indices(p, q):
    effective = tuple(r for r in range(1 - p, q + 1) if r % p)
    unknown = tuple(r for r in effective if r != q)
    return unknown, q


def build_matrix(A, p, q, beta, rows, prime):
    """Tail matrix at depth `rows`: one row per order ell=1..rows."""
    unknown, fixed = indices(p, q)
    all_indices = unknown + (fixed,)
    columns = [series(A, r, p, max(rows + r * beta, 0), prime)
               for r in all_indices]
    matrix = []
    for ell in range(1, rows + 1):
        matrix.append([
            col[ell + r * beta] if 0 <= ell + r * beta < len(col) else 0
            for r, col in zip(all_indices, columns)
        ])
    return matrix, unknown


def analyse(matrix, width, prime):
    """(rank, rank_defect, inconsistent_rows, solvable, column orders).

    Solvability is decided by the reduced augmented system: an all-zero
    coefficient row with nonzero right-hand side is a defect, exactly the
    wave-3 convention, applied independently at each depth and prime.
    """
    rows = [row[:width] + [(-row[width]) % prime] for row in matrix]
    rank = 0
    for col in range(width):
        pivot = next((i for i in range(rank, len(rows))
                      if rows[i][col] % prime), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv = pow(rows[rank][col], -1, prime)
        rows[rank] = [(x * inv) % prime for x in rows[rank]]
        for i in range(len(rows)):
            if i == rank:
                continue
            factor = rows[i][col] % prime
            if factor:
                rows[i] = [(x - factor * y) % prime
                           for x, y in zip(rows[i], rows[rank])]
        rank += 1
    defects = sum(1 for row in rows
                  if not any(row[:width]) and row[width] % prime)
    orders = []
    for col in range(width + 1):
        order = next((i + 1 for i, row in enumerate(matrix)
                      if row[col]), None)
        orders.append(order)
    return {"r": rank, "d": width - rank, "i": defects,
            "s": defects == 0, "o": orders}


def analyse_model(A, p, q, beta, depth, prime):
    unknown, _ = indices(p, q)
    matrix, _ = build_matrix(A, p, q, beta, depth, prime)
    return analyse(matrix, len(unknown), prime)


def sample_DLE(beta, s, rng, prime, mode):
    """Wave-3 sampler plus the new spanE sampler.

    SpanE keeps the stratum semantics exact: Pi, N, Q are computed as exact
    Euclidean quotients modulo the prime and combined with random small-span
    coefficients, so sampled points lie in the forced residual sector rather
    than in the generic sector that wave 3 already saturated.
    """
    if mode == "dense":
        d = [rng.randrange(prime) for _ in range(beta)] + [1]
        ell = [rng.randrange(prime) for _ in range(s)] + [1]
        e = [rng.randrange(prime) for _ in range(beta)]
    elif mode in ("sparse", "sparseE"):
        d = [0] * beta + [1]
        ell = [0] * s + [1]
        d[rng.randrange(beta)] = rng.randrange(1, prime)
        ell[rng.randrange(s)] = rng.randrange(1, prime)
        e = [0] * beta
        if mode == "sparseE":
            e[rng.randrange(beta)] = rng.randrange(1, prime)
    elif mode == "zeroE":
        d = [rng.randrange(prime) for _ in range(beta)] + [1]
        ell = [rng.randrange(prime) for _ in range(s)] + [1]
        e = [0] * beta
    elif mode == "spanE":
        d = [0] * beta + [1]
        ell = [0] * s + [1]
        for _ in range(2):
            d[rng.randrange(beta)] = rng.randrange(1, prime)
            ell[rng.randrange(s - 1) if s > 1 else 0] = rng.randrange(prime)
        e3 = 3 * pow(8, -1, prime) % prime
        pi_q = polydivmod(scale(mul(ell, ell, prime), e3, prime), d, prime)
        n_q = polydivmod(mul(ell, pi_q, prime), d, prime)
        q_q = polydivmod(mul(ell, n_q, prime), d, prime)
        e = [0] * beta
        for basis in (ell, pi_q, n_q, q_q):
            if basis and any(basis):
                e = add(e, scale(basis, rng.randrange(prime), prime), prime)
        e = add(e, [rng.randrange(prime)], prime)
        if len(e) > beta:
            e = e[:beta]
    else:
        raise ValueError(mode)
    return d, ell, e


def enumerate_beta3(box):
    """Exhaustive support-restricted beta=3 box sweep (T2 strata).

    D = t^3 + c0 + c1*t over the box pairs (excluding c=(0,0)); L = t^2 + l0;
    E = e0 + e1*t (excluding (0,0)), with integral coefficients reduced
    independently modulo each audit prime at use time.  The archived wave-3
    truncated-tail control family D = t^3 + c t, L = t^2 + c, E = 0 is
    skipped: the exact characteristic-zero replay already classified it
    (first omitted nonzero coefficient -7/384 at order 25).  A support-restricted
    box cannot reach the monomial reduction D=t^3+c t, L=t, and the single
    recorded non-reduced control (1,1,1) is skipped with the family.
    """
    values = list(range(-box, box + 1))
    for c0 in values:
        for c1 in values:
            if c0 == 0 and c1 == 0:
                continue
            d = [c0, c1, 0, 1]
            for l0 in values:
                ell = [l0, 0, 1]
                if (c0, c1) == (1, 1) and l0 == 1:
                    continue
                for e0 in values:
                    for e1 in values:
                        if e0 == 0 and e1 == 0:
                            continue
                        e = [e0, e1, 0]
                        yield d, ell, e


def run_one(p, q, beta, s, d, ell, e, mode, primes, U1, U2):
    """One case through four oracle models: {truncated, full} x {first, second prime}.

    All four evaluations reduce the same integral (D, L, E) modulo each prime,
    and each model counts only full zero-coefficient/inconsistent rows: that
    count is independent of the scaling of the reduced row by any unit, hence
    identical for every prime exceeding the fixed characteristic-zero
    denominators, and its vanishing is the exact-Q test by exactness.  The
    truncated model additionally equals the archived wave-3 solver semantics on
    every sample (wave-3 comparability; check_w4_oracle.py reverifies both
    facts). A true truncated-tail survivor has both models consistent, so
    empty strata in the box sweep are information under the exact semantics;
    the model_agrees flag records depth sensitivity per record.
    """
    p1, p2 = primes
    record = {"p": p, "q": q, "beta": beta, "s": s,
              "remainder_degree": beta + s, "mode": mode,
              "primes": [p1, p2], "depth_truncated": U1, "depth_full": U2,
              "tail_rows": U1, "tail_rows_deep": U2}
    record["case_sha256"] = hashlib.sha256(json.dumps(
        {"p": p, "q": q, "beta": beta, "s": s, "mode": mode,
         "primes": [p1, p2], "D": d, "L": ell, "E": e},
        sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    models = {}
    for depth_name, depth in (("truncated", U1), ("full", U2)):
        for prime in (p1, p2):
            A = add(power(d, p, prime), mul(ell, d, prime), prime)
            A = add(A, e, prime)
            models[f"{depth_name}_{prime}"] = analyse_model(
                A, p, q, beta, depth, prime)
    t1 = models[f"truncated_{p1}"]
    t2 = models[f"truncated_{p2}"]
    f1 = models[f"full_{p1}"]
    f2 = models[f"full_{p2}"]
    record["rank"] = t1["r"]
    record["rank_defect"] = t1["d"]
    record["inconsistent_rows"] = t1["i"]
    record["consistent_mod_prime"] = t1["s"]
    record["first_nonzero_orders"] = t1["o"]
    record["rank_deep_p1"] = f1["r"]
    record["consistent_deep_p1"] = f1["s"]
    record["consistent_deep_p2"] = f2["s"]
    record["first_nonzero_orders_deep_p1"] = f1["o"]
    record["model_agrees"] = t1["s"] == f1["s"]
    record["primes_agree"] = (t1["s"] == t2["s"] and f1["s"] == f2["s"]
                              and t1["r"] == t2["r"] and f1["r"] == f2["r"])
    if t1["s"] and f1["s"] and f2["s"]:
        record["deep_survivor_candidate"] = True
        record["D"] = d
        record["L"] = ell
        record["E"] = e
    return record


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, required=True)
    parser.add_argument("--q", type=int, required=True)
    parser.add_argument("--beta", type=int, required=True)
    parser.add_argument("--s", type=int, required=True)
    parser.add_argument("--mode", choices=("dense", "sparse", "sparseE",
                                          "zeroE", "spanE", "enumerate3"),
                        required=True)
    parser.add_argument("--samples", type=int, default=240)
    parser.add_argument("--box", type=int, default=3,
                        help="half-width of the enumerate3 coefficient box")
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--primes", type=str, default="1009,10007")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.p < 2 or args.q <= args.p or args.q % args.p == 0:
        raise SystemExit("require p>=2, q>p, and q not divisible by p")
    if args.beta < 2 or not (1 <= args.s < args.beta):
        raise SystemExit("require beta>=2 and 1<=s<beta")
    p1, p2 = (int(x) for x in args.primes.split(","))
    if min(p1, p2) <= 2 * args.p * args.beta + 3 * args.beta:
        raise SystemExit("both primes must exceed 2*p*beta+3*beta so that "
                         "every series-recurrence denominator and every "
                         "constant Magnus coefficient stays invertible")
    U1 = args.p * args.beta - 2
    U2 = 2 * args.p * args.beta - 2
    rng = random.Random(args.seed)
    records = []
    if args.mode == "enumerate3":
        if args.beta != 3 or args.s != 2:
            raise SystemExit("enumerate3 requires beta=3 and s=2")
        for (d, ell, e) in enumerate_beta3(args.box):
            records.append(run_one(args.p, args.q, args.beta, args.s,
                                   d, ell, e, args.mode, (p1, p2), U1, U2))
    else:
        for _ in range(args.samples):
            d, ell, e = sample_DLE(args.beta, args.s, rng, p1, args.mode)
            records.append(run_one(args.p, args.q, args.beta, args.s,
                                   d, ell, e, args.mode, (p1, p2), U1, U2))
    result = {
        "schema": "jc2-general-pq-tail-search/4-deep-dual-prime",
        "status": "SEARCH_COMPLETE",
        "parameters": {key: (str(value) if isinstance(value, Path) else value)
                       for key, value in vars(args).items()},
        "unknown_indices": list(indices(args.p, args.q)[0]),
        "consistent_mod_prime": sum(r["consistent_mod_prime"] for r in records),
        "deep_solvable_mod_p1": sum(r["consistent_deep_p1"]["s"] for r in records),
        "deep_solvable_mod_p2": sum(r["consistent_deep_p2"]["s"] for r in records),
        "model_disagreements": sum(1 for r in records if not r["model_agrees"]),
        "prime_disagreements": sum(1 for r in records if not r["primes_agree"]),
        "records": records,
        "scope": ("Finite-field conjecture mining at two primes with a deep "
                  "full-tail oracle; no characteristic-zero exclusion is "
                  "inferred from modular inconsistency."),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    serialized = (json.dumps(result, indent=2) + "\n").encode()
    if args.output.suffix == ".gz":
        with gzip.open(args.output, "wb", compresslevel=6) as stream:
            stream.write(serialized)
        output_sha256 = hashlib.sha256(serialized).hexdigest()
    else:
        args.output.write_bytes(serialized)
        output_sha256 = hashlib.sha256(serialized).hexdigest()
    receipt = {"status": result["status"], "output_sha256": output_sha256}
    receipt_file = receipt_path(args.output)
    receipt_tmp = receipt_file.with_suffix(receipt_file.suffix + ".tmp")
    receipt_tmp.write_text(json.dumps(receipt, indent=2) + "\n")
    receipt_tmp.replace(receipt_file)
    print(json.dumps({"p": args.p, "q": args.q, "beta": args.beta,
                      "s": args.s, "mode": args.mode,
                      "records": len(records),
                      "trunc_solvable": result["consistent_mod_prime"],
                      "deep_solvable_p1": result["deep_solvable_mod_p1"],
                      "model_disagreements": result["model_disagreements"],
                      "prime_disagreements": result["prime_disagreements"]}))


if __name__ == "__main__":
    main()
