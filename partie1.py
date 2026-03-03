#NETOYAGE ET VALIDATION 
def valider(enregistrement):
    """
    Renvoie (True, "") si l'enregistrement est valide,
    sinon (False, "raison : ...").
    Critères : nom non vide, matière non vide, groupe non vide,
               note numérique, note dans [0, 20].
    """
    nom, matiere, note, groupe = enregistrement

    if not nom or not isinstance(nom, str) or nom.strip() == "":
        return (False, "raison : nom erroné (vide)")

    if not matiere or not isinstance(matiere, str) or matiere.strip() == "":
        return (False, "raison : matière erronée (vide)")

    if not groupe or not isinstance(groupe, str) or groupe.strip() == "":
        return (False, "raison : groupe erroné (vide)")

    # Vérification que la note est numérique
    if note is None:
        return (False, "raison : note erronée (None)")

    try:
        note_float = float(note)
    except (ValueError, TypeError):
        return (False, f"raison : note erronée ('{note}' non numérique)")

    if not (0 <= note_float <= 20):
        return (False, f"raison : note erronée ({note_float} hors [0, 20])")

    return (True, "")


# ── Séparation en trois structures ──────────────────────────

valides        = []   # liste de tuples nettoyés (note en float)
erreurs        = []   # liste de dictionnaires  {"ligne": ..., "raison": ...}
doublons_exact = set()  # set des tuples bruts répétés exactement

# Première passe : détecter les doublons exacts
vus = {}
for enr in donnees:
    vus[enr] = vus.get(enr, 0) + 1

for enr, count in vus.items():
    if count > 1:
        doublons_exact.add(enr)

# Deuxième passe : valider et dispatcher
for enr in donnees:
    ok, raison = valider(enr)
    if ok:
        nom, matiere, note, groupe = enr
        valides.append((nom, matiere, float(note), groupe))
    else:
        erreurs.append({"ligne": enr, "raison": raison})

# Dédupliquer les valides (on garde une seule occurrence des tuples exacts valides)
valides_uniques = []
vus_valides = set()
for enr in valides:
    if enr not in vus_valides:
        valides_uniques.append(enr)
        vus_valides.add(enr)
valides = valides_uniques


print("=" * 60)
print("PARTIE 1 — NETTOYAGE ET VALIDATION")
print("=" * 60)
print(f"\n✅ Enregistrements valides ({len(valides)}) :")
for v in valides:
    print(f"   {v}")

print(f"\n❌ Erreurs ({len(erreurs)}) :")
for e in erreurs:
    print(f"   Ligne : {e['ligne']}  →  {e['raison']}")

print(f"\n🔁 Doublons exacts détectés ({len(doublons_exact)}) :")
for d in doublons_exact:
    print(f"   {d}")