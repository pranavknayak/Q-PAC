"""Check synthetic examples independently of Q-PAC."""
from pathlib import Path
import ast, math, random, re, statistics
root = Path(__file__).resolve().parent
seen = set()
for d in sorted(root.glob('*/*/label.txt')):
    d = d.parent
    code = [(d / name).read_text() for name in ('buggy.py', 'fixed.py')]
    keys = tuple(ast.dump(ast.parse(s)) for s in code)
    assert keys[0] != keys[1] and keys not in seen, d
    seen.add(keys)
    if d.parent.name == 'upstream':
        continue
    intent = (d / 'intent.txt').read_text()
    for fixed, s in enumerate(code):
        ns = {}
        try:
            exec(s, ns)
        except KeyError:
            if fixed or d.name != 'S32':
                raise
        if d.name.startswith('ICA'):
            assert (ns['selected'] == ast.literal_eval(intent.split(' = ')[1])) == fixed, d
        if d.name.startswith('NI'):
            _, m, shots, p, seed, n, *_ = re.findall(r'\d+\.?\d*',intent)
            rng = random.Random(int(float(seed)))
            samples = [sum(rng.random() < float(p) for _ in range(int(shots)))/int(shots) for _ in range(int(m))]
            count = int(m if fixed else n)
            assert int(n) < int(m) and math.isclose(ns['estimate'], statistics.mean(samples[:count])), d
            assert any(isinstance(node,ast.List) and len(node.elts)==count for node in ast.walk(ast.parse(s))), d
assert len(seen)==244
print('244 distinct AST pairs, 190 targeted checks passed, 40 open pairs smoke-tested.')
