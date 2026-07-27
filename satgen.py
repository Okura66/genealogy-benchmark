"""
Reconstruction v4 — SAT-backed, scalable, with NON-LOCAL constraints.

Two new things:

(2) SCALE. Uniqueness is proven with a SAT solver: find a model, add a blocking
    clause forbidding exactly that parent-assignment, solve again. UNSAT on the
    second call == provably unique. This replaces the backtracker that could not
    reach 40+ people.

(3) NON-LOCAL CLUES. Every clue so far was locally checkable (look at two
    people, decide). These are not — they can only be used by reasoning over the
    whole assignment at once:
        n_founders(k)    exactly k people have no parents in the list
        n_children(x,k)  x has exactly k children in the list
        childless(x)     x has no children in the list

Soundness discipline: the SAT encoding is regression-tested against the
brute-force enumerator on small instances (where both are feasible) before being
trusted at scale. Acyclicity IS encoded (transitive closure) so the uniqueness
proof matches the stated rules rather than being accidentally weaker.
"""
from __future__ import annotations
import random
from dataclasses import dataclass
from itertools import combinations
from typing import Dict, List, Tuple, Optional
from pysat.solvers import Minisat22
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

import kinship as K
from kinship import Person, Tree, MALE, FEMALE


# ---------------- tree ------------------------------------------------------
def big_tree(generations: int, branching: int, remarriage: float,
             seed: int) -> Dict[str, frozenset]:
    rng = random.Random(seed)
    people: Dict[int, Person] = {}
    nid = [0]
    pm = K._name_pool(K._M_ROOTS, rng)
    pf = K._name_pool(K._F_ROOTS, rng)

    def new(g):
        i = nid[0]; nid[0] += 1
        pool = pm if g == MALE else pf
        people[i] = Person(i, g, pool.pop())
        return i

    fa, mo = new(MALE), new(FEMALE)
    couples = [(fa, mo)]
    for _ in range(generations - 1):
        nxt = []
        for (h, w) in couples:
            for _ in range(rng.randint(1, branching)):
                if not pm or not pf:
                    break
                c = new(rng.choice([MALE, FEMALE]))
                people[c].parents = [h, w]
                if rng.random() < 0.75 and pm and pf:
                    sp = new(FEMALE if people[c].gender == MALE else MALE)
                    nxt.append((c, sp) if people[c].gender == MALE else (sp, c))
            if rng.random() < remarriage and pm and pf:
                keep = h if rng.random() < 0.5 else w
                new_sp = new(FEMALE if people[keep].gender == MALE else MALE)
                hc = new(rng.choice([MALE, FEMALE]))
                people[hc].parents = [keep, new_sp]
        couples = nxt
        if not couples:
            break
    nm = {i: p.name for i, p in people.items()}
    return {nm[i]: frozenset(nm[x] for x in p.parents) for i, p in people.items()}


# ---------------- SAT encoding ---------------------------------------------
class Enc:
    def __init__(self, people: List[str], acyclic: bool = True):
        self.people = people
        self.pool = IDPool()
        self.cnf: List[List[int]] = []
        self.p = {}      # p[(c,a)] : a is a parent of c
        self.f = {}      # f[c]     : c is a founder
        for c in people:
            self.f[c] = self.pool.id(("f", c))
            for a in people:
                if a != c:
                    self.p[(c, a)] = self.pool.id(("p", c, a))
        # founder <-> zero parents ; non-founder -> exactly two
        for c in people:
            pv = [self.p[(c, a)] for a in people if a != c]
            for v in pv:
                self.cnf.append([-self.f[c], -v])          # founder -> no parents
            self.cnf.append([self.f[c]] + pv)              # not founder -> some parent
            # non-founder -> exactly 2
            enc = CardEnc.equals(lits=pv, bound=2, vpool=self.pool,
                                 encoding=EncType.seqcounter)
            for cl in enc.clauses:
                self.cnf.append([self.f[c]] + cl)
        if acyclic:
            self._acyclic()

    def _acyclic(self):
        anc = {}
        P = self.people
        for a in P:
            for b in P:
                if a != b:
                    anc[(a, b)] = self.pool.id(("anc", a, b))
        for c in P:
            for a in P:
                if a != c:
                    self.cnf.append([-self.p[(c, a)], anc[(a, c)]])
        for a in P:
            for b in P:
                if b == a:
                    continue
                for d in P:
                    if d in (a, b):
                        continue
                    self.cnf.append([-anc[(a, b)], -anc[(b, d)], anc[(a, d)]])
        for a in P:
            for b in P:
                if a != b:
                    self.cnf.append([-anc[(a, b)], -anc[(b, a)]])

    def _fresh(self):
        return self.pool.id(("aux", len(self.cnf), random.random()))

    def _and(self, lits: List[int]) -> int:
        """aux <-> AND(lits)"""
        z = self._fresh()
        for l in lits:
            self.cnf.append([-z, l])
        self.cnf.append([z] + [-l for l in lits])
        return z

    def add_clue(self, cl):
        k = cl[0]
        P, p, f = self.people, self.p, self.f
        if k == "founder":
            self.cnf.append([f[cl[1]]])
        elif k == "both":
            _, a, b, c = cl
            self.cnf += [[p[(c, a)]], [p[(c, b)]]]
        elif k == "parent":
            self.cnf.append([p[(cl[2], cl[1])]])
        elif k == "notparent":
            self.cnf.append([-p[(cl[2], cl[1])]])
        elif k == "or_parent":
            _, x, y, z = cl
            self.cnf.append([p[(y, x)], p[(z, x)]])
        elif k == "sameparents":
            _, a, b = cl
            self.cnf.append([-f[a]])
            for x in P:
                if x not in (a, b):
                    self.cnf.append([-p[(a, x)], p[(b, x)]])
                    self.cnf.append([-p[(b, x)], p[(a, x)]])
                elif x == a:
                    self.cnf.append([-p[(b, a)]])
                elif x == b:
                    self.cnf.append([-p[(a, b)]])
        elif k in ("halfsib", "sibling"):
            _, a, b = cl
            shared = []
            for x in P:
                if x in (a, b):
                    continue
                shared.append(self._and([p[(a, x)], p[(b, x)]]))
            if k == "sibling":
                self.cnf.append(shared)
            else:
                enc = CardEnc.equals(lits=shared, bound=1, vpool=self.pool,
                                     encoding=EncType.seqcounter)
                self.cnf += [list(c) for c in enc.clauses]
        elif k == "grand":
            _, g, c = cl
            opts = [self._and([p[(c, m)], p[(m, g)]])
                    for m in P if m not in (c, g)]
            self.cnf.append(opts)
        elif k == "auncle":
            _, a, c = cl
            opts = []
            for m in P:                     # m = parent of c
                if m in (c, a):
                    continue
                for x in P:                 # x = shared parent of m and a
                    if x in (m, a, c):
                        continue
                    opts.append(self._and([p[(c, m)], p[(m, x)], p[(a, x)]]))
            self.cnf.append(opts if opts else [1, -1])
        # ---- NON-LOCAL ----
        elif k == "n_founders":
            enc = CardEnc.equals(lits=[f[c] for c in P], bound=cl[1],
                                 vpool=self.pool, encoding=EncType.seqcounter)
            self.cnf += [list(c) for c in enc.clauses]
        elif k == "childless":
            x = cl[1]
            for c in P:
                if c != x:
                    self.cnf.append([-p[(c, x)]])
        elif k == "n_children":
            _, x, n = cl
            lits = [p[(c, x)] for c in P if c != x]
            enc = CardEnc.equals(lits=lits, bound=n, vpool=self.pool,
                                 encoding=EncType.seqcounter)
            self.cnf += [list(c) for c in enc.clauses]
        else:
            raise ValueError(k)


def sat_solutions(people: List[str], clues, cap: int = 2, acyclic: bool = True):
    """Return up to `cap` distinct parent-assignments satisfying all clues."""
    e = Enc(people, acyclic=acyclic)
    for cl in clues:
        e.add_clue(cl)
    pvars = [(key, v) for key, v in e.p.items()]
    s = Minisat22(bootstrap_with=e.cnf)
    out = []
    while len(out) < cap and s.solve():
        model = set(l for l in s.get_model() if l > 0)
        assign: Dict[str, set] = {c: set() for c in people}
        for (c, a), v in pvars:
            if v in model:
                assign[c].add(a)
        out.append({c: frozenset(v) for c, v in assign.items()})
        s.add_clause([-v if v in model else v for _, v in pvars])
    s.delete()
    return out


def is_unique(people, clues, truth, acyclic=True) -> bool:
    sols = sat_solutions(people, clues, cap=2, acyclic=acyclic)
    return len(sols) == 1 and sols[0] == truth


# ---------------- clue candidates ------------------------------------------
def candidates(truth: Dict[str, frozenset], rng, sample_indirect: int = 900):
    people = sorted(truth)
    direct, indirect, glob = [], [], []
    for c in people:
        pars = truth[c]
        if not pars:
            direct.append(("founder", c))
        else:
            a, b = sorted(pars)
            direct.append(("both", a, b, c))
            direct.append(("parent", a, c))
            direct.append(("parent", b, c))
    children = {x: sorted(c for c in people if x in truth[c]) for x in people}
    # non-local
    glob.append(("n_founders", sum(1 for c in people if not truth[c])))
    for x in people:
        if not children[x]:
            glob.append(("childless", x))
        else:
            glob.append(("n_children", x, len(children[x])))
    # local indirect
    pool = []
    for a, b in combinations(people, 2):
        sh = len(truth[a] & truth[b])
        if truth[a] and truth[a] == truth[b]:
            pool.append(("sameparents", a, b))
        elif sh == 1:
            pool.append(("halfsib", a, b))
        if sh >= 1:
            pool.append(("sibling", a, b))
    for c in people:
        for g in sorted({g for m in truth[c] for g in truth.get(m, ())}):
            pool.append(("grand", g, c))
        for m in sorted(truth[c]):
            for u in people:
                if u != m and truth.get(u) and len(truth[u] & truth[m]) >= 1:
                    pool.append(("auncle", u, c))
        for m in sorted(truth[c]):
            decoys = [d for d in people if d != c and d != m and m not in truth[d]]
            if decoys:
                pool.append(("or_parent", m, c, rng.choice(decoys)))
    for _ in range(2 * len(people)):
        c, x = rng.choice(people), rng.choice(people)
        if x != c and x not in truth[c]:
            pool.append(("notparent", x, c))
    pool = sorted(set(pool))
    rng.shuffle(pool)
    indirect = pool[:sample_indirect]
    return direct, indirect, glob


def render(cl) -> str:
    k = cl[0]
    if k == "founder":     return f"{cl[1]} has no parents in this list."
    if k == "both":        return f"{cl[3]} is a child of {cl[1]} and {cl[2]}."
    if k == "parent":      return f"{cl[1]} is a parent of {cl[2]}."
    if k == "notparent":   return f"{cl[1]} is NOT a parent of {cl[2]}."
    if k == "or_parent":   return f"{cl[1]} is a parent of {cl[2]} or of {cl[3]}."
    if k == "sameparents": return f"{cl[1]} and {cl[2]} have the same two parents."
    if k == "halfsib":     return (f"{cl[1]} and {cl[2]} share exactly one parent "
                                   f"(half-siblings).")
    if k == "sibling":     return f"{cl[1]} and {cl[2]} share at least one parent."
    if k == "grand":       return f"{cl[1]} is a grandparent of {cl[2]}."
    if k == "auncle":      return f"{cl[1]} is an aunt or uncle of {cl[2]}."
    if k == "n_founders":  return (f"Exactly {cl[1]} of the people listed have no "
                                   f"parents in this list.")
    if k == "childless":   return f"{cl[1]} has no children in this list."
    if k == "n_children":  return (f"{cl[1]} has exactly {cl[2]} "
                                   f"{'child' if cl[2]==1 else 'children'} in this list.")
    raise ValueError(k)


NONLOCAL = {"n_founders", "childless", "n_children"}
LOCAL_INDIRECT = {"halfsib", "sibling", "grand", "auncle", "or_parent",
                  "notparent", "sameparents"}


def build(truth: Dict[str, frozenset], rng, sat_budget: int = 700,
          keep_nonlocal: bool = True):
    """Greedily strip clues while SAT still proves uniqueness. Direct clues are
    dropped first so indirect and non-local ones must carry the deduction."""
    people = sorted(truth)
    direct, indirect, glob = candidates(truth, rng)
    kept = list(direct) + list(indirect) + list(glob)
    assert is_unique(people, kept, truth), "full clue set must be unique"

    order = (sorted(direct, key=lambda c: rng.random()) +
             sorted(indirect, key=lambda c: rng.random()))
    if not keep_nonlocal:
        order += sorted(glob, key=lambda c: rng.random())
    calls = 0
    for cl in order:
        if calls >= sat_budget:
            break
        if cl not in kept:
            continue
        trial = [c for c in kept if c != cl]
        calls += 1
        if is_unique(people, trial, truth):
            kept = trial
    # drop redundant non-local ones too, but only after the rest is minimal
    for cl in sorted(glob, key=lambda c: rng.random()):
        if calls >= sat_budget + 250:
            break
        if cl not in kept:
            continue
        trial = [c for c in kept if c != cl]
        calls += 1
        if is_unique(people, trial, truth):
            kept = trial
    return kept, calls


def prompt(people: List[str], clues_text: List[str]) -> str:
    return (
        "Reconstruct the family tree from the clues below.\n"
        f"People ({len(people)}): {', '.join(people)}.\n"
        "Each person either has exactly two parents (both named in this list), or "
        "has no parents in this list. Parents are an unordered pair; no sexes are "
        "involved. Nobody can be their own ancestor. Some people are half-siblings "
        "(sharing exactly one parent), so 'sharing a parent' does NOT imply having "
        "the same two parents.\n\n"
        "Clues (in no particular order):\n"
        + "\n".join(f"  - {c}" for c in clues_text) +
        "\n\nOutput ONLY JSON: {\"parents\": {\"Name\": [\"P1\", \"P2\"], ...}} "
        "for every person (order irrelevant; empty list if the person has no "
        "parents in the list)."
    )
