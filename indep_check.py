"""
Independent VALIDITY checker (parses the delivered text, incl. non-local clues).
Cannot prove uniqueness at scale — that is the SAT solver's job — but it does
validate the semantics -> rendering -> stated-rules chain for every clue type.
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
