from fractions import Fraction

inp = open("in").read().splitlines()

known = {}
lines = {}
counts = {}
pointmap = {}


def substitute(coeffs, cons, mapping):
    ncoeffs = coeffs.copy()
    nx, ny = cons
    for c, k in coeffs.items():
        if c not in mapping:
            continue
        ncoeffs[c] -= k
        coeffs2, cons2 = mapping[c]
        nx += k * cons2[0]
        ny += k * cons2[1]
        for c2, k2 in coeffs2.items():
            ncoeffs.setdefault(c2, 0)
            ncoeffs[c2] += k * k2
    ncoeffs = {k: v for k, v in ncoeffs.items() if v != 0}
    return (ncoeffs, (nx, ny))


for i, it in enumerate(inp):
    code, *info = it.split()
    if "at" in info:
        loc = info[-1].split(",")
        x, y = int(loc[0]), int(loc[1])
        known[code] = ({}, (x, y))
    elif "from" in info:
        loc = info[1].split(",")
        x, y = int(loc[0]), int(loc[1])
        frm = info[-1]
        lines[i] = {code: ({frm: 1}, (x, y)), frm: ({code: 1}, (-x, -y))}
        counts[i] = 2
        pointmap.setdefault(code, []).append(i)
        pointmap.setdefault(frm, []).append(i)

    elif "between" in info:
        a, b, c = info[-3], code, info[-1]
        lines[i] = {
            b: ({a: Fraction(1, 2), c: Fraction(1, 2)}, (0, 0)),
            a: ({b: 2, c: -1}, (0, 0)),
            c: ({a: -1, b: 2}, (0, 0)),
        }
        counts[i] = 3
        pointmap.setdefault(a, []).append(i)
        pointmap.setdefault(b, []).append(i)
        pointmap.setdefault(c, []).append(i)


def find(target):
    formulas = dict(known)
    deps = dict(counts)
    unk = 0
    queue = list(formulas.keys())
    while len(queue) != 0:
        code = queue.pop()
        for it in pointmap.get(code, []):
            count = deps[it] - 1
            deps[it] = count
            if count == 1:
                equas = lines[it]
                sub = next((u for u in equas.keys() if u not in formulas), None)
                if sub is None:
                    continue
                sub_coeffs, sub_cons = equas[sub]
                ncoeffs, ncons = substitute(sub_coeffs, sub_cons, formulas)
                formulas[sub] = (ncoeffs, ncons)
                queue.append(sub)
                deps[it] = 0

            elif count == 0:
                coeffs, cons = formulas[code]
                rcoeffs, rcons = lines[it][code]
                rcoeffs, rcons = substitute(rcoeffs, rcons, formulas)
                ncoeffs = coeffs.copy()
                nx, ny = cons[0] - rcons[0], cons[1] - rcons[1]
                for c, k in rcoeffs.items():
                    ncoeffs.setdefault(c, 0)
                    ncoeffs[c] -= k
                ncoeffs = {k: v for k, v in ncoeffs.items() if v != 0}

                if len(ncoeffs) == 0:
                    assert nx == 0 and ny == 0
                    continue
                eli = list(ncoeffs.keys())[0]
                kk = Fraction(ncoeffs.pop(eli))
                nx = -nx / kk
                ny = -ny / kk
                for c, k in ncoeffs.items():
                    ncoeffs[c] = -k / kk
                for sym, (feffs, fcons) in formulas.items():
                    if eli not in feffs:
                        continue
                    res = substitute(feffs, fcons, {eli: (ncoeffs, (nx, ny))})
                    formulas[sym] = res

        if len(queue) == 0:
            k = next(
                (
                    sym
                    for k, v in deps.items()
                    if v > 1
                    for sym in lines[k].keys()
                    if sym not in formulas
                ),
                None,
            )
            if k is None:
                break
            formulas[k] = ({f"_{unk}": 1}, (0, 0))
            queue.append(k)
            unk += 1
        if target in formulas:
            formula = formulas[target]
            if len(formula[0]) == 0:
                return formula
    return formulas[target]


for name in ("SHOVEL", "X"):
    coeffs, (x, y) = find(name)
    print(name, "fk" if coeffs else f"{x},{y}")