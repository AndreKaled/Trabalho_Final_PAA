"""
Verificação por força bruta da construção de Miltzow (2012, Teorema 1)
adaptada à regra de sobrevivência (perde quem não consegue mover).

Versão DIRIGIDA do grafo. Para cada fórmula pequena
    psi = EXISTS x1 FORALL x2 : C_1 and ... and C_k
compara (a) a verdade de psi com (b) o vencedor do jogo no grafo G_psi.
Uso: python3 verifica_reducao_dirigida.py
"""
import itertools
import sys

sys.setrecursionlimit(10000)


def qbf_true(n, clauses):
    # EXISTS x1 FORALL x2 EXISTS x3 ... (n par); literal = (variavel, sinal)
    def val(i, a):
        if i > n:
            return all(any((a[v] if s > 0 else not a[v]) for v, s in cl) for cl in clauses)
        r = [val(i + 1, {**a, i: b}) for b in (False, True)]
        return any(r) if i % 2 == 1 else all(r)

    return val(1, {})


def construir(n, clauses):
    ids, out = {}, []

    def v(nm):
        if nm not in ids:
            ids[nm] = len(out)
            out.append(set())
        return ids[nm]

    def arco(a, b):
        out[v(a)].add(v(b))
        v(b)

    k = len(clauses)
    for i in range(1, n + 1):  # gadgets de variavel
        dono, outro = ("a", "b") if i % 2 else ("b", "a")
        for L in "TF":  # T_i = literal x_i, F_i = literal not x_i
            arco(f"{dono}{i}", f"{L}{i}")
            arco(f"{L}{i}", f"{dono}{i+1}")
        arco(f"{outro}{i}", f"p{i}")
        arco(f"p{i}", f"{outro}{i+1}")  # passo forcado

    ant = f"a{n+1}"  # fila de espera de A: k-1 vertices
    for t in range(k - 1):
        arco(ant, f"u{t}")
        ant = f"u{t}"

    for j in range(k):  # ciclo de clausulas, dummy, literais
        arco(ant, f"c{j}")
        arco(f"b{n+1}", f"c{j}")
        arco(f"c{j}", f"c{(j+1) % k}")
        arco(f"c{j}", "d")
        for var, s in clauses[j]:
            arco(f"c{j}", f"{'T' if s > 0 else 'F'}{var}")

    return ids, out


def a_vence(ids, out):
    memo = {}

    def vence(mask, pa, pb, vez):  # True se quem joga vence
        ch = (mask, pa, pb, vez)
        if ch in memo:
            return memo[ch]
        p = pa if vez == 0 else pb
        r = False
        for w in out[p]:
            if not (mask >> w) & 1:
                m2 = mask | (1 << w)
                nxt = vence(m2, w, pb, 1) if vez == 0 else vence(m2, pa, w, 0)
                if not nxt:
                    r = True
                    break
        memo[ch] = r
        return r

    a, b = ids["a1"], ids["b1"]
    return vence((1 << a) | (1 << b), a, b, 0)


lits = [(v, s) for v in (1, 2) for s in (1, -1)]
pool = [
    c
    for r in (1, 2)
    for c in itertools.combinations(lits, r)
    if not (len(c) == 2 and c[0][0] == c[1][0])
]
total = ruins = verd = 0
for k in (2, 3):
    for cls in itertools.combinations_with_replacement(pool, k):
        cl = [list(c) for c in cls]
        t = qbf_true(2, cl)
        r = a_vence(*construir(2, cl))
        total += 1
        verd += t
        if r != t:
            ruins += 1
            print("DIVERGENCIA:", cl, "jogo:", r, "formula:", t)
print(
    f"formulas testadas: {total} (verdadeiras: {verd}, falsas: {total-verd}); "
    f"divergencias: {ruins}"
)
if ruins:
    raise SystemExit(1)
