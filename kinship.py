"""
Kinship substrate. We build a ground-truth family tree first; every relation is
then just a lookup in that tree, so the oracle is exact and the answer is known
by construction.

Relation step-functions return SETS of people. A path like
"the sister of the father of X" is function composition:
    sister(father({X})).
A path is WELL-POSED (unique answer) iff every step maps to exactly one person.
The generator only emits such paths, giving Sudoku-style uniqueness for free.
"""
from __future__ import annotations
import random
from dataclasses import dataclass, field
from typing import List, Optional, Set, Dict, Callable

MALE, FEMALE = "M", "F"

_M_ROOTS = ["Karl", "Otto", "Hugo", "Bruno", "Felix", "Marco", "Ivan", "Leon",
            "Piotr", "Sven", "Arlo", "Cyrus", "Dario", "Emil", "Gustav", "Nils",
            "Rafael", "Tomas", "Viktor", "Anton"]
_F_ROOTS = ["Bianca", "Delphine", "Ingrid", "Nadia", "Sofia", "Petra", "Lena",
            "Mira", "Elsa", "Cora", "Anouk", "Freya", "Greta", "Halima",
            "Iris", "Juno", "Lucia", "Nora", "Olga", "Vera"]
_SUFFIX = ["", "sen", "ov", "ard", "ette", "ina", "ko", "us", "ia", "el"]

def _name_pool(roots, rng):
    pool = []
    for suf in _SUFFIX:
        for r in roots:
            pool.append(r if suf == "" else r + suf)
    rng.shuffle(pool)
    return pool

MALE_NAMES = _M_ROOTS      # kept for reference/imports
FEMALE_NAMES = _F_ROOTS


@dataclass
class Person:
    pid: int
    gender: str
    name: str = ""
    parents: List[int] = field(default_factory=list)   # 0 or 2 pids
    spouse: Optional[int] = None


@dataclass
class Tree:
    people: Dict[int, Person]

    # ---- primitive lookups (all return sets of pids) ----
    def parents(self, p): return set(self.people[p].parents)
    def father(self, p): return {x for x in self.people[p].parents if self.people[x].gender == MALE}
    def mother(self, p): return {x for x in self.people[p].parents if self.people[x].gender == FEMALE}
    def spouse(self, p):
        s = self.people[p].spouse
        return {s} if s is not None else set()
    def children(self, p): return {q for q, per in self.people.items() if p in per.parents}
    def sons(self, p): return {c for c in self.children(p) if self.people[c].gender == MALE}
    def daughters(self, p): return {c for c in self.children(p) if self.people[c].gender == FEMALE}
    def siblings(self, p):
        pr = set(self.people[p].parents)
        if not pr: return set()
        return {q for q, per in self.people.items()
                if q != p and pr & set(per.parents)}
    def brothers(self, p): return {s for s in self.siblings(p) if self.people[s].gender == MALE}
    def sisters(self, p): return {s for s in self.siblings(p) if self.people[s].gender == FEMALE}

    # ---- one-step derived (composition of primitives) ----
    def uncles(self, p):
        return {s for pa in self.people[p].parents for s in self.brothers(pa)}
    def aunts(self, p):
        return {s for pa in self.people[p].parents for s in self.sisters(pa)}
    def grandfathers(self, p):
        return {g for pa in self.people[p].parents for g in self.father(pa)}
    def grandmothers(self, p):
        return {g for pa in self.people[p].parents for g in self.mother(pa)}
    def cousins(self, p):
        out = set()
        for pa in self.people[p].parents:
            for sib in self.siblings(pa):
                out |= self.children(sib)
        return out
    def nephews(self, p):
        return {c for sib in self.siblings(p) for c in self.sons(sib)}
    def nieces(self, p):
        return {c for sib in self.siblings(p) for c in self.daughters(sib)}


# Registry of steps usable in a query path. Gendered where possible so most are
# single-valued; the generator still checks single-valuedness at build time.
STEPS: Dict[str, Callable[[Tree, int], Set[int]]] = {
    "father": Tree.father, "mother": Tree.mother,
    "husband": Tree.spouse, "wife": Tree.spouse,
    "son": Tree.sons, "daughter": Tree.daughters,
    "brother": Tree.brothers, "sister": Tree.sisters,
    "uncle": Tree.uncles, "aunt": Tree.aunts,
    "grandfather": Tree.grandfathers, "grandmother": Tree.grandmothers,
    "cousin": Tree.cousins, "nephew": Tree.nephews, "niece": Tree.nieces,
}
# gender constraint of the RESULT of each step (for spouse we split by label)
STEP_RESULT_GENDER = {
    "father": MALE, "grandfather": MALE, "son": MALE, "brother": MALE,
    "uncle": MALE, "nephew": MALE, "husband": MALE,
    "mother": FEMALE, "grandmother": FEMALE, "daughter": FEMALE, "sister": FEMALE,
    "aunt": FEMALE, "niece": FEMALE, "wife": FEMALE,
    "cousin": None,
}


def apply_step(tree: Tree, step: str, pid: int) -> Set[int]:
    res = STEPS[step](tree, pid)
    g = STEP_RESULT_GENDER[step]
    if g is not None:
        res = {x for x in res if tree.people[x].gender == g}
    return res


def resolve_path(tree: Tree, anchor: int, steps: List[str]) -> Set[int]:
    """Walk 'the steps[-1] of ... the steps[0] of anchor'. steps[0] applied first."""
    cur = {anchor}
    for s in steps:
        nxt = set()
        for pid in cur:
            nxt |= apply_step(tree, s, pid)
        cur = nxt
    return cur


def generate_tree(generations: int, branching: int, seed: int) -> Tree:
    rng = random.Random(seed)
    people: Dict[int, Person] = {}
    nid = [0]
    used_m, used_f = _name_pool(_M_ROOTS, rng), _name_pool(_F_ROOTS, rng)

    def new_person(gender):
        pid = nid[0]; nid[0] += 1
        name = (used_m.pop() if gender == MALE else used_f.pop())
        p = Person(pid, gender, name)
        people[pid] = p
        return pid

    def marry(a, b):
        people[a].spouse = b; people[b].spouse = a

    # founder couple
    fa, mo = new_person(MALE), new_person(FEMALE)
    marry(fa, mo)
    current_couples = [(fa, mo)]

    for _ in range(generations - 1):
        next_couples = []
        for (h, w) in current_couples:
            n_children = rng.randint(1, branching)
            for _ in range(n_children):
                cg = rng.choice([MALE, FEMALE])
                c = new_person(cg)
                people[c].parents = [h, w]
                # some children marry an incoming spouse and continue the line
                if rng.random() < 0.7 and (used_m and used_f):
                    sg = FEMALE if cg == MALE else MALE
                    sp = new_person(sg)
                    marry(c, sp)
                    next_couples.append((c, sp) if cg == MALE else (sp, c))
        current_couples = next_couples
        if not current_couples:
            break
    return Tree(people)
