from donnees import unites_enseignement, etudiants

inscrits_par_ue = {ue["code"]: set() for ue in unites_enseignement}

for etudiant in etudiants:
    for code_ue in etudiant["ues"]:
        if code_ue in inscrits_par_ue:
            inscrits_par_ue[code_ue].add(etudiant["id"])

graphe = {}
for ue in unites_enseignement:
    graphe[ue["code"]] = []


codes = list(graphe.keys())

for i in range(len(codes)):
    for j in range(i + 1, len(codes)):
        ue1 = codes[i]
        ue2 = codes[j]

        conflit = inscrits_par_ue[ue1] & inscrits_par_ue[ue2]

        if conflit:
            graphe[ue1].append(ue2)
            graphe[ue2].append(ue1)

print("=" * 50)
print("     LISTE D'ADJACENCE — GRAPHE DE CONFLITS")
print("=" * 50)

for sommet, voisins in graphe.items():
    print(f"  {sommet} -> {voisins}")

nb_sommets = len(graphe)
print()
print(f"  Nombre de sommets : {nb_sommets}")

nb_aretes = sum(len(v) for v in graphe.values()) // 2
print(f"  Nombre d'arêtes   : {nb_aretes}")

print()
print("=" * 50)
print("     DEGRÉ DE CHAQUE SOMMET")
print("=" * 50)

for sommet in graphe:
    degre = len(graphe[sommet])
    print(f"  {sommet} => degré {degre}")

print("=" * 50)
