"""
Self-contained scorer — XL grid (31 people, global constraints).
No dependency outside the stdlib. Answer key and clues included.

    python3 score_xl.py                  # self-test: must print 'ok'
    from score_xl import score_answer ; score_answer({"parents": {...}})

Three verdicts: legal / valid / identical.
valid=True and identical=False  ->  BENCH BUG (under-determined puzzle), discard run.
"""

import re
def parse(clues, people):
    out=[]
    for s in clues:
        t=s.strip().rstrip('.')
        specs=[
         (r"Exactly (\d+) of the people listed have no parents in this list","n_founders"),
         (r"(\w+) has no children in this list","childless"),
         (r"(\w+) has exactly (\d+) child(?:ren)? in this list","n_children"),
         (r"(\w+) has no parents in this list","founder"),
         (r"(\w+) is a child of (\w+) and (\w+)","both"),
         (r"(\w+) is NOT a parent of (\w+)","notparent"),
         (r"(\w+) is a parent of (\w+) or of (\w+)","either"),
         (r"(\w+) is a parent of (\w+)","parent"),
         (r"(\w+) and (\w+) have the same two parents","sametwo"),
         (r"(\w+) and (\w+) share exactly one parent \(half-siblings\)","half"),
         (r"(\w+) and (\w+) share at least one parent","sib"),
         (r"(\w+) is a grandparent of (\w+)","grand"),
         (r"(\w+) is an aunt or uncle of (\w+)","auncle"),
        ]
        for rx,k in specs:
            m=re.fullmatch(rx,t)
            if m: out.append((k,)+m.groups()); break
        else: raise ValueError('unparsed: %r'%s)
    known=set(people)
    for c in out:
        for tok in c[1:]:
            if not tok.isdigit() and tok not in known:
                raise ValueError('unknown person %r in %r'%(tok,c))
    return out

def check(cons, A, people):
    kids={x:[c for c in people if x in A[c]] for x in people}
    for c in cons:
        k=c[0]
        if k=='founder' and len(A[c[1]])!=0: return False,c
        if k=='both' and A[c[1]]!=frozenset({c[2],c[3]}): return False,c
        if k=='parent' and c[1] not in A[c[2]]: return False,c
        if k=='notparent' and c[1] in A[c[2]]: return False,c
        if k=='either' and c[1] not in A[c[2]] and c[1] not in A[c[3]]: return False,c
        if k=='sametwo' and (A[c[1]]!=A[c[2]] or len(A[c[1]])!=2): return False,c
        if k=='half' and len(A[c[1]]&A[c[2]])!=1: return False,c
        if k=='sib' and len(A[c[1]]&A[c[2]])<1: return False,c
        if k=='grand' and not any(c[1] in A[p] for p in A[c[2]]): return False,c
        if k=='auncle' and not any(p!=c[1] and len(A[p]&A[c[1]])>=1 for p in A[c[2]]): return False,c
        if k=='n_founders' and sum(1 for p in people if not A[p])!=int(c[1]): return False,c
        if k=='childless' and kids[c[1]]: return False,c
        if k=='n_children' and len(kids[c[1]])!=int(c[2]): return False,c
    return True,None

def no_cycle(A):
    for st0 in A:
        seen,st=set(),list(A[st0])
        while st:
            x=st.pop()
            if x==st0: return False
            if x in seen: continue
            seen.add(x); st.extend(A.get(x,()))
    return True


PEOPLE = ["Antonel", "Antonina", "Arloko", "Arlous", "Brunous", "Cyrusko", "Darioel", "Felixsen", "Freya", "Gretaard", "Gretaette", "Gustavina", "Halimasen", "Irisette", "Irisina", "Juno", "Junoina", "Junoko", "Junosen", "Lenaus", "Leonov", "Nadiaard", "Nadiasen", "Nilsina", "Ottoia", "Ottoko", "Petraina", "Petraov", "Piotrov", "Tomasard", "Tomasus"]
CLUES = [
 "Lenaus has no children in this list.",
 "Arlous is a parent of Junoina or of Brunous.",
 "Irisette has exactly 2 children in this list.",
 "Irisina is a grandparent of Halimasen.",
 "Irisette is a parent of Tomasard or of Nadiaard.",
 "Arlous and Lenaus share exactly one parent (half-siblings).",
 "Gustavina is a parent of Tomasard or of Ottoia.",
 "Cyrusko and Piotrov share exactly one parent (half-siblings).",
 "Junoina and Tomasard share at least one parent.",
 "Nilsina is a grandparent of Arlous.",
 "Arloko is a parent of Ottoia or of Nilsina.",
 "Arlous has exactly 1 child in this list.",
 "Junosen and Nadiasen have the same two parents.",
 "Junoko has exactly 1 child in this list.",
 "Halimasen and Piotrov have the same two parents.",
 "Antonel and Freya have the same two parents.",
 "Petraina is a parent of Irisina or of Darioel.",
 "Arloko has exactly 3 children in this list.",
 "Petraov has exactly 4 children in this list.",
 "Tomasus is a parent of Darioel or of Felixsen.",
 "Nilsina is a grandparent of Freya.",
 "Irisina has exactly 3 children in this list.",
 "Petraina is a grandparent of Petraov.",
 "Darioel and Ottoia share at least one parent.",
 "Nadiaard has exactly 2 children in this list.",
 "Brunous is a parent of Freya or of Felixsen.",
 "Exactly 14 of the people listed have no parents in this list.",
 "Freya has no children in this list.",
 "Brunous is a grandparent of Junosen.",
 "Petraina is a parent of Antonina or of Petraov.",
 "Gretaard has no children in this list.",
 "Leonov is a parent of Cyrusko or of Tomasard.",
 "Nadiasen and Ottoia have the same two parents.",
 "Arlous and Gretaard share at least one parent.",
 "Juno has exactly 3 children in this list.",
 "Gretaard and Lenaus share exactly one parent (half-siblings).",
 "Nilsina has exactly 2 children in this list.",
 "Antonina has exactly 3 children in this list."
]
TRUTH = {"Nilsina": [], "Petraina": [], "Irisina": ["Nilsina", "Petraina"], "Brunous": [], "Antonina": ["Nilsina", "Petraina"], "Nadiaard": [], "Antonel": ["Brunous", "Irisina"], "Juno": [], "Freya": ["Brunous", "Irisina"], "Petraov": ["Brunous", "Irisina"], "Arloko": [], "Gretaard": ["Antonina", "Nadiaard"], "Arlous": ["Antonina", "Nadiaard"], "Irisette": [], "Junoko": [], "Lenaus": ["Antonina", "Junoko"], "Halimasen": ["Antonel", "Juno"], "Piotrov": ["Antonel", "Juno"], "Leonov": [], "Cyrusko": ["Juno", "Leonov"], "Nadiasen": ["Arloko", "Petraov"], "Ottoko": [], "Ottoia": ["Arloko", "Petraov"], "Gretaette": [], "Junosen": ["Arloko", "Petraov"], "Tomasus": [], "Darioel": ["Petraov", "Tomasus"], "Junoina": ["Arlous", "Irisette"], "Felixsen": [], "Gustavina": [], "Tomasard": ["Gustavina", "Irisette"]}


def _norm(pred):
    if isinstance(pred, dict) and "parents" in pred: pred = pred["parents"]
    out = {}
    for k, v in pred.items():
        vals = [] if not v else [x for x in v if x not in (None, "", "____", "-")]
        out[str(k).strip()] = frozenset(str(x).strip() for x in vals)
    return out


def score_answer(pred, verbose=True):
    P = _norm(pred); T = {k: frozenset(v) for k, v in TRUTH.items()}
    names = set(PEOPLE); problems = []
    for p in PEOPLE:
        if p not in P: problems.append("%s absent" % p); continue
        s = P[p]
        if len(s) not in (0, 2): problems.append("%s: %d parents" % (p, len(s)))
        for x in s:
            if x not in names: problems.append("%s: unknown parent %r" % (p, x))
        if p in s: problems.append("%s: own parent" % p)
    legal = (not problems) and no_cycle({k: v for k, v in P.items() if k in names})

    valid = False; why = None
    if legal:
        ok, bad = check(parse(CLUES, PEOPLE), {k: P[k] for k in PEOPLE}, PEOPLE)
        valid, why = ok, bad

    c = m = w = tot = 0
    for person, tp in T.items():
        pp = P.get(person, frozenset())
        tot += len(tp); c += len(tp & pp); m += len(tp - pp); w += len(pp - tp)
    acc = c / tot if tot else 1.0
    identical = all(P.get(k, frozenset()) == v for k, v in T.items())
    verdict = ("BENCH BUG (valid but != reference)" if (valid and not identical)
               else "ok" if identical else
               "model error" if legal else "malformed answer")
    if verbose:
        print("acc=%.3f  correct=%d missing=%d wrong=%d /%d" % (acc, c, m, w, tot))
        print("legal=%s valid=%s identical=%s -> %s" % (legal, valid, identical, verdict))
        if why: print("first violated clue:", why)
        if problems: print("problems:", problems[:5])
    return {"edge_accuracy": round(acc, 3), "correct": c, "missing": m, "wrong": w,
            "total": tot, "legal": legal, "valid": valid, "identical": identical,
            "verdict": verdict}


if __name__ == "__main__":
    print("self-test on the reference:")
    score_answer({"parents": TRUTH})
