#!/usr/bin/env python3
"""Exact finite weighted contraction of the COMPLETE R8-8 coefficient system.

Predictions fixed before execution:
* Pivot equations vanish IDENTICALLY after reconstruction; every other original
  Jacobian coefficient is the corresponding retained compatibility residual.
* For the stated F_1009 profiles, the numbers of kernel inputs after the full
  gauge slice are 18 (b4 Q2), 7 (b8 Q1), and 22 (b8 Q3).
* All source rows, both source parameters, and every zero coefficient remain.
* No claim of residual emptiness follows from the contraction.
The theorem is characteristic-zero; finite-field checks are regressions only.
No Groebner bases. The residuals are arithmetic circuits, not truncated series.
"""
from __future__ import annotations
from collections import defaultdict
from math import factorial
from time import perf_counter
import argparse
import json
from pathlib import Path
import sympy as sp

P = 1009
COUNT = 0


def check(ok, message):
    global COUNT
    COUNT += 1
    if not ok:
        raise AssertionError(message)


def plus(*polys):
    out = defaultdict(int)
    for f in polys:
        for k, v in f.items():
            out[k] = (out[k]+v) % P
    return {k: v for k, v in out.items() if v}


def product(f, g):
    out = defaultdict(int)
    for (i, h), a in f.items():
        for (j, k), b in g.items():
            out[i+j, h+k] = (out[i+j, h+k]+a*b) % P
    return {k: v for k, v in out.items() if v}


def derivative(f, side):
    return {(i-(side == 0), h-(side == 1)): a*(i if side == 0 else h) % P
            for (i, h), a in f.items() if a*(i if side == 0 else h) % P}


def jacobian(f, g):
    return plus(product(derivative(f, 0), derivative(g, 1)),
                {k: -v for k, v in product(derivative(f, 1), derivative(g, 0)).items()})


def series(A, nu, order):
    # Binomial expansion, independently of the differential recurrence.
    out, power, choose = [0]*(order+1), [1]+[0]*order, 1
    for k in range(order+1):
        out = [(a+choose*b) % P for a, b in zip(out, power)]
        power = [sum(power[h-j]*A[j] for j in range(1, min(h, len(A)-1)+1)) % P
                 for h in range(order+1)]
        choose = choose*(nu-k)*pow(k+1, -1, P) % P
    return out


class Circuit:
    """Hash-consed polynomial straight-line program over F_P."""
    def __init__(self):
        self.nodes, self.index, self.inputs = [], {}, []
        self.zero, self.one = self.const(0), self.const(1)

    def node(self, key):
        if key not in self.index:
            self.index[key] = len(self.nodes)
            self.nodes.append(key)
        return self.index[key]

    def const(self, value):
        return self.node(('c', int(value) % P))

    def variable(self, name, weight):
        i = self.node(('x', len(self.inputs)))
        self.inputs.append((name, weight))
        return i

    def add(self, a, b):
        if a == self.zero:
            return b
        if b == self.zero:
            return a
        A, B = self.nodes[a], self.nodes[b]
        if A[0] == B[0] == 'c':
            return self.const(A[1]+B[1])
        return self.node(('+', min(a, b), max(a, b)))

    def mul(self, a, b):
        if self.zero in (a, b):
            return self.zero
        if a == self.one:
            return b
        if b == self.one:
            return a
        A, B = self.nodes[a], self.nodes[b]
        if A[0] == B[0] == 'c':
            return self.const(A[1]*B[1])
        return self.node(('*', min(a, b), max(a, b)))

    def scale(self, c, a):
        return self.mul(self.const(c), a)

    def power(self, a, n):
        out = self.one
        for _ in range(n):
            out = self.mul(out, a)
        return out

    def evaluate(self, values):
        out = []
        for node in self.nodes:
            op = node[0]
            if op == 'c':
                v = node[1]
            elif op == 'x':
                v = values[node[1]]
            elif op == '+':
                v = out[node[1]]+out[node[2]]
            else:
                v = out[node[1]]*out[node[2]]
            out.append(v % P)
        return out


def contract(label):
    b, pp, q, m, n, A, ell = label
    R, ss, N = b*q+pp, b-2, len(A)-1+ell
    check(P > b*(m+n), 'fixture prime exceeds product degrees')
    B = series(A, n*pow(m, -1, P) % P, N)
    check(all(B[j] == 0 for j in range(ell+1, N)), 'entire profile gap')
    check(A[-1]*B[ell]*B[N] % P != 0, 'nonzero profile endpoints')
    faces = [{(d-j*q, b*d-j*R): c for j, c in enumerate(cs) if c}
             for d, cs in ((m, A), (n, B[:ell+1]))]
    jj = jacobian(*faces)
    check(set(jj) == {(ss, 0)}, 'FULL face Jacobian from derivatives')
    chi = jj[ss, 0]
    circuit = Circuit()
    sigma = circuit.variable('sigma', R+q)
    tau = circuit.variable('tau', R)
    coeff, weight, groups = {}, {}, defaultdict(list)
    gauge = {(0, 0, 0)} | {(1, j*m, b*j*m) for j in range((n-1)//m+1)}
    supports = [[], []]
    for side, d in enumerate((m, n)):
        support = [(d, b*d)] + [(i, h) for i in range(d)
                  for h in range(max(0, (R*i-pp*d+q-1)//q), b*d)]
        for i, h in support:
            key, w = (side, i, h), pp*d-R*i+q*h
            check(w >= 0, 'every support deficit nonnegative')
            if key in gauge:
                continue
            supports[side].append(key)
            weight[key] = w
            if w == 0:
                coeff[key] = circuit.const(faces[side].get((i, h), 0))
            else:
                groups[w].append(key)
    # Enumerate ALL nonzero monomial-pair contributions, not a row prefix.
    rows = defaultdict(lambda: defaultdict(list))
    for fk in supports[0]:
        _, i, h = fk
        for gk in supports[1]:
            _, j, k = gk
            scale = (i*k-h*j) % P
            if scale:
                rows[weight[fk]+weight[gk]][i+j-1, h+k-1].append((scale, fk, gk))
    source = {}
    for k in range(ss+1):
        for l in range(ss-k+1):
            u = ss-k-l
            scalar = chi*(factorial(ss)//(factorial(u)*factorial(k)*factorial(l)))
            mon, w = (u, k), (R+q)*k+R*l
            source[mon] = circuit.scale(-scalar, circuit.mul(circuit.power(sigma, k), circuit.power(tau, l)))
            rows[w][mon]  # Include even source-only rows.
    residual, pivots, ranks = {}, set(), {}
    for w in sorted(set(rows) | set(groups)):
        keys = groups[w]
        col = {key: j for j, key in enumerate(keys)}
        mons = sorted(rows[w])
        mat, rhs = [], []
        for mon in mons:
            line = [0]*len(keys)
            value = source.get(mon, circuit.zero)
            for sc, fk, gk in rows[w][mon]:
                if weight[fk] == w and w > 0 and weight[gk] == 0:
                    line[col[fk]] = (line[col[fk]]+sc*faces[1].get(gk[1:], 0)) % P
                elif weight[gk] == w and w > 0 and weight[fk] == 0:
                    line[col[gk]] = (line[col[gk]]+sc*faces[0].get(fk[1:], 0)) % P
                else:
                    check(fk in coeff and gk in coeff, 'strictly lower-weight nonlinear inputs')
                    value = circuit.add(value, circuit.scale(sc, circuit.mul(coeff[fk], coeff[gk])))
            mat.append(line)
            rhs.append(value)
        origins, pivotcols = list(mons), []
        for j in range(len(keys)):
            pos = len(pivotcols)
            k = next((k for k in range(pos, len(mat)) if mat[k][j]), None)
            if k is None:
                continue
            mat[pos], mat[k] = mat[k], mat[pos]
            rhs[pos], rhs[k] = rhs[k], rhs[pos]
            origins[pos], origins[k] = origins[k], origins[pos]
            inv = pow(mat[pos][j], -1, P)
            mat[pos] = [a*inv % P for a in mat[pos]]
            rhs[pos] = circuit.scale(inv, rhs[pos])
            for k in range(len(mat)):
                if k != pos and mat[k][j]:
                    a = mat[k][j]
                    mat[k] = [(x-a*y) % P for x, y in zip(mat[k], mat[pos])]
                    rhs[k] = circuit.add(rhs[k], circuit.scale(-a, rhs[pos]))
            pivotcols.append(j)
        free = [j for j in range(len(keys)) if j not in pivotcols]
        for j in free:
            coeff[keys[j]] = circuit.variable('z_'+'_'.join(map(str, keys[j])), w)
        for k, j in enumerate(pivotcols):
            value = circuit.scale(-1, rhs[k])
            for f in free:
                value = circuit.add(value, circuit.scale(-mat[k][f], coeff[keys[f]]))
            coeff[keys[j]] = value
            pivots.add(origins[k])
        for k in range(len(pivotcols), len(mat)):
            check(not any(mat[k]), 'every complementary row has zero linear block')
            residual[origins[k]] = rhs[k]
        ranks[w] = (len(keys), len(pivotcols))
    return dict(label=label, field=P, circuit=circuit, coeff=coeff, weight=weight,
                faces=faces, chi=chi, residual=residual, pivots=pivots, ranks=ranks)


def replay(model, expected):
    b, pp, q, m, n, _, _ = model['label']
    C = model['circuit']
    check(len(C.inputs)-2 == expected, 'kernel count equals independent complete-kernel fixture')
    check(all(w < pp*(m+n) for _, w in C.inputs[2:]), 'no high-weight or Euler-resonant kernel input')
    # Three exact evaluations, including zeros, plus the zero source origin.
    for seed in (0, 1, 7):
        vals = [0 if seed == 0 else ((i+seed)**3+11*i) % P for i in range(len(C.inputs))]
        evaluated = C.evaluate(vals)
        polys = [{key[1:]: evaluated[ref] for key, ref in model['coeff'].items()
                  if key[0] == side and evaluated[ref]} for side in (0, 1)]
        source = {}
        ss = b-2
        for k in range(ss+1):
            for l in range(ss-k+1):
                u = ss-k-l
                a = model['chi']*(factorial(ss)//(factorial(u)*factorial(k)*factorial(l)))
                source[u, k] = (source.get((u, k), 0)+a*pow(vals[0], k, P)*pow(vals[1], l, P)) % P
        direct = plus(jacobian(*polys), {k: -v for k, v in source.items()})
        for mon in model['pivots']:
            check(direct.get(mon, 0) == 0, 'original selected Jacobian row exactly zero')
        for mon, ref in model['residual'].items():
            check(direct.get(mon, 0) == evaluated[ref], 'every original complementary row replayed')
        check(set(direct) <= set(model['residual']), 'NO omitted output monomial')
        if seed == 0:
            check(direct == {}, 'origin is the exact face, source sigma=tau=0')
        else:
            check(direct != {}, 'arbitrary kernel values are NOT accepted as completions')
    nonzero = sum(ref != C.zero for ref in model['residual'].values())
    print(f'PASS b={b}, Q={q}: {sum(a for a, r in model["ranks"].values())} coefficients -> '
          f'{len(C.inputs)-2} kernel + 2 source inputs; '
          f'{len(model["pivots"])} pivot rows, {len(model["residual"])} retained rows '
          f'({nonzero} circuit-nonzero); {len(C.nodes)} circuit nodes', flush=True)


def exact_oracles():
    x, y, z, a, sigma = sp.symbols('x y z a sigma')
    equations = [2*x+a*a-sigma, 3*y+x*a, z-x*y, x*z+a*y+sigma*a]
    sub = {x: (sigma-a*a)/2}
    sub[y] = sp.expand(-sub[x]*a/3)
    sub[z] = sp.expand(sub[x]*sub[y])
    check(all(sp.expand(f.subs(sub)) == 0 for f in equations[:3]), 'characteristic-zero triangular graph')
    check(sp.expand(equations[-1].subs(sub)) != 0, 'characteristic-zero complementary obstruction retained')
    r, v = sp.symbols('r v')
    J = lambda F, G: sp.expand(sp.diff(F, r)*sp.diff(G, v)-sp.diff(F, v)*sp.diff(G, r))
    F = r+v**3
    check(J(F, v+F**2) == 1, 'automorphism control')
    H = r+v**2
    check(J(H**2, H**3) == 0, 'Jacobian-zero composition control')
    A, B = r**2*v*(v+1)**3, r*v*(v+1)
    check(J(A, B) == sp.expand(A), 'Abhyankar control')
    for root in (sp.Rational(1, 5), sp.Rational(2, 5)):
        aa = [sp.S.One, sp.S.One, root]
        bb = [sp.S.One]
        for k in range(1, 6):
            bb.append(sp.expand(sum(((sp.Rational(7, 5)+1)*j-k)*aa[j]*bb[k-j]
                       for j in range(1, min(k, 2)+1))/k))
        f = sum(c*r**(5-2*j)*v**(15-7*j) for j, c in enumerate(aa))
        g = sum(c*r**(7-2*j)*v**(21-7*j) for j, c in enumerate(bb[:4]))
        check(bb[4] == 0 and bb[5] != 0, 'both rational leading-profile roots retained')
        check(J(f, g) == 25*bb[5]*r, 'both full rational face identities')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', type=Path, help='write modular residual circuits and exact reconstruction')
    args = parser.parse_args()
    start = perf_counter()
    fixtures = [((4, 1, 2, 7, 18, [1, 1, 313, 115], 8), 18),
                ((8, 5, 1, 5, 13, [1, 1, 224, 856], 8), 7),
                ((8, 5, 3, 11, 29, [1, 1, 838, 323], 8), 22)]
    for label, dim in fixtures:
        model = contract(label)
        replay(model, dim)
        if args.export:
            args.export.mkdir(parents=True, exist_ok=True)
            data = {k: model[k] for k in ('label', 'field', 'chi')}
            data.update(inputs=model['circuit'].inputs, nodes=model['circuit'].nodes,
                        coefficients=[[*key, ref] for key, ref in model['coeff'].items()],
                        residuals=[[*mon, ref] for mon, ref in model['residual'].items()],
                        pivots=sorted(model['pivots']))
            (args.export/f'b{label[0]}_Q{label[2]}_mod{P}.json').write_text(json.dumps(data)+'\n')
    exact_oracles()
    elapsed = perf_counter()-start
    check(elapsed < 60, '60 second cap')
    print(f'PASS: {COUNT} exact checks in {elapsed:.3f} seconds; no Groebner basis')


if __name__ == '__main__':
    main()
