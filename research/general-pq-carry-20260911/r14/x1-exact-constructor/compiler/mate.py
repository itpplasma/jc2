"""Complete sparse polynomial Q-mate equations and rational-only graph elimination.

Scope: P=x+sum_{r>=2} x^r f_r(y), arbitrary fixed finite Q rectangle.
Every coefficient of J(P,Q)-1 is kept, including rows outside that rectangle.
Parameter coefficients remain polynomial; no parameter or unknown minor is inverted.
"""
from __future__ import annotations
from dataclasses import dataclass
from collections import defaultdict
import sympy as s


@dataclass
class MateSystem:
    p_terms: dict[tuple[int,int], s.Expr]
    q_bounds: tuple[int,int]

    def __post_init__(self):
        self.p_terms={ij:s.sympify(c) for ij,c in self.p_terms.items() if c != 0}
        if self.p_terms.get((1,0)) != 1:
            raise ValueError('This eliminator requires the specified x term')
        if any(i<2 for (i,j) in self.p_terms if (i,j)!=(1,0)):
            raise ValueError('Additional P terms must have x exponent at least two')
        if min(self.q_bounds)<0 or any(min(ij)<0 for ij in self.p_terms):
            raise ValueError('Polynomial exponents required')
        nx,ny=self.q_bounds
        self.q_support=tuple((i,j) for i in range(nx+1) for j in range(ny+1))
        self.rows={}
        for k,l in self.q_support:
            for (i,j),c in self.p_terms.items():
                factor=i*l-j*k
                if not factor:
                    continue
                key=(i+k-1,j+l-1)
                row=self.rows.setdefault(key,{})
                row[k,l]=s.expand(row.get((k,l),0)+factor*c)
        self.rows.setdefault((0,0),{})
        self.rows={row:{ij:c for ij,c in entries.items() if c!=0}
                   for row,entries in self.rows.items()}

    def eliminate(self):
        """Return graph, ALL unused row residuals, and exact provenance on demand."""
        nx,ny=self.q_bounds
        q0=s.symbols(f'c0:{nx+1}')
        graph={(i,0):q0[i] for i in range(nx+1)}
        pivot_rows=set()
        for i in range(nx+1):
            for j in range(1,ny+1):
                row=(i,j-1)
                entries=self.rows[row]
                if entries.get((i,j)) != j:
                    raise AssertionError('Derivative pivot is not the fixed integer j')
                rest=s.Integer(-1) if row==(0,0) else s.Integer(0)
                for ij,coefficient in entries.items():
                    if ij==(i,j):
                        continue
                    if ij not in graph or ij[0]>=i:
                        raise AssertionError('Nontriangular or missing column')
                    rest+=coefficient*graph[ij]
                graph[i,j]=s.expand(-rest/j)
                pivot_rows.add(row)
        residuals={}
        for row,entries in self.rows.items():
            if row in pivot_rows:
                continue
            value=s.Integer(-1) if row==(0,0) else s.Integer(0)
            residuals[row]=s.expand(value+sum(c*graph[ij] for ij,c in entries.items()))
        return graph,residuals,pivot_rows

    def certificate(self, target_row):
        """Pull one transformed residual back to the full original row ideal.

        E(row)=sum A[row,ij] q_ij - delta(row,0).  Returned cofactors C obey
        sum C[row]*E(row) == the substituted target residual.  Only integer
        derivative pivots are divided by; free q_i0 are never eliminated.
        """
        weights={target_row:s.Integer(1)}
        # Expand the selected linear row, then eliminate its nonconstant columns.
        expression=dict(self.rows[target_row])
        nx,ny=self.q_bounds
        for i in range(nx,-1,-1):
            for j in range(ny,0,-1):
                factor=s.expand(expression.get((i,j),0))
                if factor==0:
                    continue
                row=(i,j-1)
                multiplier=-factor/j
                weights[row]=s.expand(weights.get(row,0)+multiplier)
                for ij,c in self.rows[row].items():
                    expression[ij]=s.expand(expression.get(ij,0)+multiplier*c)
        return {row:c for row,c in weights.items() if c!=0}

    def check_certificate(self, weights):
        """Evaluate against EVERY column, not only the visibly selected ones."""
        columns={ij:s.Integer(0) for ij in self.q_support}
        source=s.Integer(0)
        for row,weight in weights.items():
            if row not in self.rows:
                raise ValueError('Unknown original Jacobian row')
            for ij,c in self.rows[row].items():
                columns[ij]+=weight*c
            if row==(0,0):
                source-=weight
        return {ij:s.expand(c) for ij,c in columns.items() if s.expand(c)!=0},s.expand(source)
