"""Recount the census quoted in series-a-normalizer-20261111/scope-notes.md (N <= 60: 227 solutions,
124 with a = 1, 67 with (a, n) = (1, 2)) with the reviewer's own enumerator of Orevkov (8)-(15)."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from review_computation_orevkov import solutions

S = [s for N in range(1, 61) for s in solutions(N)]
a1 = [s for s in S if s['a'] == 1]
print('N <= 60: %d solutions; a = 1: %d; (a,n) = (1,2): %d' % (len(S), len(a1), sum(s['n'] == 2 for s in a1)))
