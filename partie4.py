# ANALYSE AVANCEE ET DETECTION D ANOMALIES
SEUIL_MOYENNE_FAIBLE   = 10.0   # seuil groupe faible
SEUIL_ECART_IMPORTANT  = 8.0    # seuil écart min/max instable

# Structure d'alertes : dict { type_alerte : [éléments concernés] }
alertes = {
    "notes_multiples_meme_matiere": [],
    "profil_incomplet":             [],
    "groupe_moyenne_faible":        [],
    "ecart_notes_important":        [],
}

# ── 4.1  Étudiants avec plusieurs notes pour une même matière ─
for nom, matieres in notes_par_etudiant.items():
    for mat, notes in matieres.items():
        if len(notes) > 1:
            alertes["notes_multiples_meme_matiere"].append(
                {"etudiant": nom, "matiere": mat, "notes": notes}
            )

# ── 4.2  Profils incomplets (pas de note dans toutes les matières) ─
for nom, matieres in notes_par_etudiant.items():
    matieres_manquantes = matieres_distinctes - set(matieres.keys())
    if matieres_manquantes:
        alertes["profil_incomplet"].append(
            {"etudiant": nom, "matieres_manquantes": matieres_manquantes}
        )

# ── 4.3  Groupes avec moyenne générale faible ───────────────
for groupe, etuds in etudiants_par_groupe.items():
    notes_groupe = []
    for nom in etuds:
        for mat, notes in notes_par_etudiant[nom].items():
            notes_groupe.extend(notes)
    moy_groupe = round(moyenne(notes_groupe), 2)
    if moy_groupe < SEUIL_MOYENNE_FAIBLE:
        alertes["groupe_moyenne_faible"].append(
            {"groupe": groupe, "moyenne": moy_groupe}
        )

# ── 4.4  Étudiants avec un grand écart min/max ──────────────
for nom, matieres in notes_par_etudiant.items():
    toutes_notes = []
    for notes in matieres.values():
        toutes_notes.extend(notes)
    if len(toutes_notes) >= 2:
        ecart = max(toutes_notes) - min(toutes_notes)
        if ecart >= SEUIL_ECART_IMPORTANT:
            alertes["ecart_notes_important"].append(
                {"etudiant": nom, "ecart": round(ecart, 2),
                 "min": min(toutes_notes), "max": max(toutes_notes)}
            )


print("\n" + "=" * 60)
print("PARTIE 4 — DÉTECTION D'ANOMALIES")
print("=" * 60)

print("\n⚠️  Notes multiples pour une même matière :")
if alertes["notes_multiples_meme_matiere"]:
    for a in alertes["notes_multiples_meme_matiere"]:
        print(f"   {a['etudiant']} / {a['matiere']} → notes : {a['notes']}")
else:
    print("   Aucune.")

print("\n⚠️  Profils incomplets :")
if alertes["profil_incomplet"]:
    for a in alertes["profil_incomplet"]:
        print(f"   {a['etudiant']} — matières manquantes : {a['matieres_manquantes']}")
else:
    print("   Aucun.")

print(f"\n⚠️  Groupes avec moyenne < {SEUIL_MOYENNE_FAIBLE} :")
if alertes["groupe_moyenne_faible"]:
    for a in alertes["groupe_moyenne_faible"]:
        print(f"   {a['groupe']} → moyenne : {a['moyenne']}")
else:
    print("   Aucun.")

print(f"\n⚠️  Étudiants avec écart notes ≥ {SEUIL_ECART_IMPORTANT} :")
if alertes["ecart_notes_important"]:
    for a in alertes["ecart_notes_important"]:
        print(f"   {a['etudiant']} → min={a['min']}, max={a['max']}, écart={a['ecart']}")
else:
    print("   Aucun.")

print("\n" + "=" * 60)
print("FIN DU PROGRAMME")
print("=" * 60)