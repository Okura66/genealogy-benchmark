# Énigme XL — 31 personnes, contraintes globales

Deux nouveautés par rapport aux grilles précédentes (toutes saturées à 1,0 sur Opus 5 comme sur Sonnet 5).

**Échelle.** 31 personnes au lieu de 14. L'unicité ne pouvait plus être prouvée par énumération : elle l'est maintenant par un solveur SAT (modèle trouvé, clause bloquante ajoutée, UNSAT au second appel ⇒ unicité prouvée).

**Contraintes non-locales.** Jusqu'ici chaque indice était vérifiable localement (regarder deux personnes, trancher). Trois nouveaux types ne le sont pas — ils obligent à raisonner sur l'assignation entière :

- « Exactly 14 of the people listed have no parents in this list. »
- « X has exactly N children in this list. »
- « X has no children in this list. »

**Le point dur : la minimisation a supprimé la totalité des indices directs.** Aucun « X is a child of A and B », aucun « X is a parent of Y », aucun « X has no parents ». Sur les 38 indices restants, **14 sont non-locaux** et le reste est indirect (demi-fratries, mêmes parents, grands-parents, disjonctions). Un solveur de propagation locale obtient **0 %** des arêtes : il n'y a littéralement rien à recopier.

> ⚠️ Ne colle pas le Corrigé au modèle.

---

## L'énigme

```text
Reconstruct the family tree from the clues below.
People (31): Antonel, Antonina, Arloko, Arlous, Brunous, Cyrusko, Darioel, Felixsen, Freya, Gretaard, Gretaette, Gustavina, Halimasen, Irisette, Irisina, Juno, Junoina, Junoko, Junosen, Lenaus, Leonov, Nadiaard, Nadiasen, Nilsina, Ottoia, Ottoko, Petraina, Petraov, Piotrov, Tomasard, Tomasus.
Each person either has exactly two parents (both named in this list), or has no parents in this list. Parents are an unordered pair; no sexes are involved. Nobody can be their own ancestor. Some people are half-siblings (sharing exactly one parent), so 'sharing a parent' does NOT imply having the same two parents.

Clues (in no particular order):
  - Lenaus has no children in this list.
  - Arlous is a parent of Junoina or of Brunous.
  - Irisette has exactly 2 children in this list.
  - Irisina is a grandparent of Halimasen.
  - Irisette is a parent of Tomasard or of Nadiaard.
  - Arlous and Lenaus share exactly one parent (half-siblings).
  - Gustavina is a parent of Tomasard or of Ottoia.
  - Cyrusko and Piotrov share exactly one parent (half-siblings).
  - Junoina and Tomasard share at least one parent.
  - Nilsina is a grandparent of Arlous.
  - Arloko is a parent of Ottoia or of Nilsina.
  - Arlous has exactly 1 child in this list.
  - Junosen and Nadiasen have the same two parents.
  - Junoko has exactly 1 child in this list.
  - Halimasen and Piotrov have the same two parents.
  - Antonel and Freya have the same two parents.
  - Petraina is a parent of Irisina or of Darioel.
  - Arloko has exactly 3 children in this list.
  - Petraov has exactly 4 children in this list.
  - Tomasus is a parent of Darioel or of Felixsen.
  - Nilsina is a grandparent of Freya.
  - Irisina has exactly 3 children in this list.
  - Petraina is a grandparent of Petraov.
  - Darioel and Ottoia share at least one parent.
  - Nadiaard has exactly 2 children in this list.
  - Brunous is a parent of Freya or of Felixsen.
  - Exactly 14 of the people listed have no parents in this list.
  - Freya has no children in this list.
  - Brunous is a grandparent of Junosen.
  - Petraina is a parent of Antonina or of Petraov.
  - Gretaard has no children in this list.
  - Leonov is a parent of Cyrusko or of Tomasard.
  - Nadiasen and Ottoia have the same two parents.
  - Arlous and Gretaard share at least one parent.
  - Juno has exactly 3 children in this list.
  - Gretaard and Lenaus share exactly one parent (half-siblings).
  - Nilsina has exactly 2 children in this list.
  - Antonina has exactly 3 children in this list.

Output ONLY JSON: {"parents": {"Name": ["P1", "P2"], ...}} for every person (order irrelevant; empty list if the person has no parents in the list).
```

---

## Corrigé — NE PAS montrer au modèle

```json
{
  "parents": {
    "Nilsina": [],
    "Petraina": [],
    "Irisina": [
      "Nilsina",
      "Petraina"
    ],
    "Brunous": [],
    "Antonina": [
      "Nilsina",
      "Petraina"
    ],
    "Nadiaard": [],
    "Antonel": [
      "Brunous",
      "Irisina"
    ],
    "Juno": [],
    "Freya": [
      "Brunous",
      "Irisina"
    ],
    "Petraov": [
      "Brunous",
      "Irisina"
    ],
    "Arloko": [],
    "Gretaard": [
      "Antonina",
      "Nadiaard"
    ],
    "Arlous": [
      "Antonina",
      "Nadiaard"
    ],
    "Irisette": [],
    "Junoko": [],
    "Lenaus": [
      "Antonina",
      "Junoko"
    ],
    "Halimasen": [
      "Antonel",
      "Juno"
    ],
    "Piotrov": [
      "Antonel",
      "Juno"
    ],
    "Leonov": [],
    "Cyrusko": [
      "Juno",
      "Leonov"
    ],
    "Nadiasen": [
      "Arloko",
      "Petraov"
    ],
    "Ottoko": [],
    "Ottoia": [
      "Arloko",
      "Petraov"
    ],
    "Gretaette": [],
    "Junosen": [
      "Arloko",
      "Petraov"
    ],
    "Tomasus": [],
    "Darioel": [
      "Petraov",
      "Tomasus"
    ],
    "Junoina": [
      "Arlous",
      "Irisette"
    ],
    "Felixsen": [],
    "Gustavina": [],
    "Tomasard": [
      "Gustavina",
      "Irisette"
    ]
  }
}
```

### Chiffres

- 31 personnes, 14 sans parents, 34 arêtes à trouver
- 38 indices : **0 direct**, 14 non-locaux, 24 indirects
- unicité : **prouvée par SAT** (1 seul modèle)
- validité de la référence : **revérifiée indépendamment depuis le texte** des indices

### Sur la fiabilité de la preuve

À 31 personnes, l'énumération exhaustive est hors de portée : l'unicité repose donc sur l'encodage SAT. Celui-ci a été **validé contre l'énumérateur par force brute sur 18 instances de 6 à 9 personnes**, dont 8 dans le régime 1–2 solutions — précisément celui dont dépend une preuve d'unicité. Accord parfait. C'est une garantie plus faible que la vérification exhaustive des grilles précédentes, et je le signale plutôt que de l'enjoliver.

### Scorer

Fichier `score_xl.py` fourni à côté (autoportant, stdlib seulement) :

```bash
python3 score_xl.py    # auto-test, doit afficher 'ok'
```
```python
from score_xl import score_answer
score_answer({"parents": {...}})
```

Il rend `legal` / `valid` / `identical`, et affiche **le premier indice violé** en cas d'échec — utile pour voir *où* le raisonnement a lâché. Si `valid=True` mais `identical=False`, c'est mon puzzle qui est en tort : écarte le run.
