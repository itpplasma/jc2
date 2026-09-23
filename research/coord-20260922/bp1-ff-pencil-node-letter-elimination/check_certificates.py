"""Check archived expressions by free reduction, without GAP or subgroup algorithms.

Only certifies displayed GENS span the free generators. It does not certify
that these are the output of the geometric local-group construction.
"""
import ast
import re
from pathlib import Path

def inverse(w):
    return [-i for i in reversed(w)]

def reduce(w):
    out = []
    for i in w:
        if out and out[-1] == -i:
            out.pop()
        else:
            out.append(i)
    return out

def check_text(text, source='<certificate>'):
    # GAP pretty-prints a long GENS list over several physical lines.  Read
    # the complete Python-literal block up to the first EXPR record.
    match = re.search(r'(?ms)^GENS=(.*?)(?=^EXPR\d+=|\Z)', text)
    assert match, f'{source}: missing GENS block'
    generators = ast.literal_eval(match.group(1).strip())
    assert isinstance(generators, list), f'{source}: GENS is not a list'
    n = max((abs(i) for g in generators for i in g), default=0)
    assert n > 0, f'{source}: empty generating words'
    assert all(isinstance(i, int) and i != 0 and abs(i) <= n
               for g in generators for i in g), f'{source}: invalid GENS letter'
    expressions = {}
    for key, value in re.findall(r'(?m)^EXPR(\d+)=(.*)$', text):
        wanted = int(key)
        assert wanted not in expressions, f'{source}: duplicate EXPR{wanted}'
        expressions[wanted] = ast.literal_eval(value)
    assert sorted(expressions) == list(range(1, n + 1)), (
        f'{source}: expected EXPR1..EXPR{n}, got {sorted(expressions)}')
    for wanted, word in sorted(expressions.items()):
        assert isinstance(word, list) and all(isinstance(i, int) and i != 0 and abs(i) <= len(generators)
                                              for i in word), (
            f'{source}: invalid EXPR{wanted} word')
        expanded = []
        for i in word:
            g = generators[abs(i)-1]
            expanded.extend(g if i > 0 else inverse(g))
        assert reduce(expanded) == [wanted], (source, f'EXPR{wanted}', reduce(expanded))
    return n


def main():
    for path in sorted((Path(__file__).resolve().parent / 'logs').glob('cert_*.txt')):
        n = check_text(path.read_text(), path.name)
        print(path.name, 'PASS', n, 'free generators')


if __name__ == '__main__':
    main()
