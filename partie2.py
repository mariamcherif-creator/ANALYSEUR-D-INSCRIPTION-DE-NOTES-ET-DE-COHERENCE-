# STRUCTURATION
# ── 2.1  Matières distinctes (set) ──────────────────────────
matieres_distinctes = set()
for nom, matiere, note, groupe in valides:
    matieres_distinctes.add(matiere)

# ── 2.2  Notes par étudiant et par matière (dict imbriqué) ──
# Structure : { nom : { matiere : [note, ...] } }
notes_par_etudiant = {}
for nom, matiere, note, groupe in valides:
    if nom not in notes_par_etudiant:
        notes_par_etudiant[nom] = {}
    if matiere not in notes_par_etudiant[nom]:
        notes_par_etudiant[nom][matiere] = []
    notes_par_etudiant[nom][matiere].append(note)

# ── 2.3  Étudiants par groupe (dict de sets) ─────────────────
etudiants_par_groupe = {}
for nom, matiere, note, groupe in valides:
    if groupe not in etudiants_par_groupe:
        etudiants_par_groupe[groupe] = set()
    etudiants_par_groupe[groupe].add(nom)


print("\n" + "=" * 60)
print("PARTIE 2 — STRUCTURATION")
print("=" * 60)

print(f"\n📚 Matières distinctes : {matieres_distinctes}")

print("\n👤 Notes par étudiant et par matière :")
for etudiant, matieres in notes_par_etudiant.items():
    print(f"   {etudiant} :")
    for mat, notes in matieres.items():
        print(f"      {mat} → {notes}")

print("\n🏫 Étudiants par groupe :")
for groupe, etuds in etudiants_par_groupe.items():
    print(f"   {groupe} : {etuds}")