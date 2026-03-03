# CALCULS ET STATISTIQUES
def somme_recursive(liste, index=0):
    """Calcule la somme d'une liste de nombres par récursivité."""
    if index == len(liste):
        return 0
    return liste[index] + somme_recursive(liste, index + 1)


def moyenne(liste):
    """Calcule la moyenne d'une liste non vide."""
    if not liste:
        return 0
    return somme_recursive(liste) / len(liste)


# ── Moyennes par étudiant ────────────────────────────────────
moyennes_par_etudiant = {}
for nom, matieres in notes_par_etudiant.items():
    moyennes_par_matiere = {}
    toutes_les_notes = []

    for mat, notes in matieres.items():
        moy_mat = moyenne(notes)
        moyennes_par_matiere[mat] = round(moy_mat, 2)
        toutes_les_notes.extend(notes)

    moy_generale = round(moyenne(toutes_les_notes), 2)
    moyennes_par_etudiant[nom] = {
        "moyenne_generale": moy_generale,
        "par_matiere": moyennes_par_matiere
    }


print("\n" + "=" * 60)
print("PARTIE 3 — CALCULS ET STATISTIQUES")
print("=" * 60)
print("\n📊 Moyennes par étudiant :")
for nom, data in moyennes_par_etudiant.items():
    print(f"   {nom} — Moyenne générale : {data['moyenne_generale']}")
    for mat, moy in data["par_matiere"].items():
        print(f"      {mat} : {moy}")