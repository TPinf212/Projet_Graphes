filieres = ["INFO", "MATH", "BIOS", "PHYSIQUE"]

# ----------------------------------------------------------
# UNITÉS D'ENSEIGNEMENT
# Format : { code, nom, filiere, effectif, type_salle, surveillant }
# ----------------------------------------------------------
unites_enseignement = [
    {
        "code": "INF212",
        "nom": "Systèmes d'Information",
        "filiere": "INFO",
        "effectif": 200,
        "type_salle": "standard",
        "surveillant": "Prof AZE"
    },
    {
        "code": "INF211",
        "nom": "Programmation Web",
        "filiere": "INFO",
        "effectif": 100,
        "type_salle": "standard",
        "surveillant": "Prof AZE"
    },
    {
        "code": "MATH242",
        "nom": "Analyse Mathématique",
        "filiere": "MATH",
        "effectif": 50,
        "type_salle": "standard",
        "surveillant": "Prof TEGUEL"
    },
    {
        "code": "MATH211",
        "nom": "Algèbre Linéaire",
        "filiere": "MATH",
        "effectif": 150,
        "type_salle": "standard",
        "surveillant": "Prof TEGUEL"
    },
    {
        "code": "MATH101",
        "nom": "Mathématiques Générales",
        "filiere": "MATH",
        "effectif": 80,
        "type_salle": "standard",
        "surveillant": "Prof TEGUEL"
    },
    {
        "code": "BIOS231",
        "nom": "Biologie Cellulaire",
        "filiere": "BIOS",
        "effectif": 500,
        "type_salle": "labo",
        "surveillant": "Prof DONJO"
    },
    {
        "code": "PHY212",
        "nom": "Étude des Pendules Complexes",
        "filiere": "PHYSIQUE",
        "effectif": 362,
        "type_salle": "labo",
        "surveillant": "Prof KENGNE"
    },
]

# ----------------------------------------------------------
# ÉTUDIANTS
# Format : { id, nom, ues }
# ----------------------------------------------------------
etudiants = [
    {"id": 1,  "nom": "Etudiant_01", "ues": ["INF211", "MATH211", "INF212"]},
    {"id": 2,  "nom": "Etudiant_02", "ues": ["INF211", "PHY212"]},
    {"id": 3,  "nom": "Etudiant_03", "ues": ["MATH101", "MATH242", "MATH211"]},
    {"id": 4,  "nom": "Etudiant_04", "ues": ["BIOS231", "INF211", "MATH242"]},
    {"id": 5,  "nom": "Etudiant_05", "ues": ["PHY212", "MATH101"]},
    {"id": 6,  "nom": "Etudiant_06", "ues": ["INF212", "INF211"]},
    {"id": 7,  "nom": "Etudiant_07", "ues": ["BIOS231", "MATH242"]},
    {"id": 8,  "nom": "Etudiant_08", "ues": ["PHY212", "MATH211"]},
    {"id": 9,  "nom": "Etudiant_09", "ues": ["INF211", "INF212", "MATH242"]},
    {"id": 10, "nom": "Etudiant_10", "ues": ["INF211", "PHY212"]},
    {"id": 11, "nom": "Etudiant_11", "ues": ["MATH211", "PHY212"]},
    {"id": 12, "nom": "Etudiant_12", "ues": ["BIOS231", "MATH211"]},
    {"id": 13, "nom": "Etudiant_13", "ues": ["INF211", "INF212"]},
    {"id": 14, "nom": "Etudiant_14", "ues": ["MATH211"]},
    {"id": 15, "nom": "Etudiant_15", "ues": ["INF211", "PHY212"]},
    {"id": 16, "nom": "Etudiant_16", "ues": ["INF212", "MATH211"]},
    {"id": 17, "nom": "Etudiant_17", "ues": ["MATH242", "INF211"]},
    {"id": 18, "nom": "Etudiant_18", "ues": ["PHY212", "INF211"]},
    {"id": 19, "nom": "Etudiant_19", "ues": ["BIOS231", "MATH242"]},
    {"id": 20, "nom": "Etudiant_20", "ues": ["INF211", "MATH211"]},
]

# ----------------------------------------------------------
# SALLES
# Format : { code, nom, capacite, type }
# ----------------------------------------------------------
salles = [
    {"code": "S01", "nom": "Amphi 502",  "capacite": 500,  "type": "standard"},
    {"code": "S02", "nom": "Amphi 300",  "capacite": 300,  "type": "standard"},
    {"code": "S03", "nom": "Amphi 1000", "capacite": 1000, "type": "standard"},
    {"code": "S04", "nom": "Amphi 200",  "capacite": 200,  "type": "standard"},
    {"code": "L01", "nom": "Labo C",     "capacite": 500,  "type": "labo"},
    {"code": "L02", "nom": "Labo A",     "capacite": 100,  "type": "labo"},
    {"code": "L03", "nom": "Labo B",     "capacite": 250,  "type": "labo"},
]

# ----------------------------------------------------------
# CRÉNEAUX HORAIRES
# ----------------------------------------------------------
creneaux = [
    {"id": 1,  "jour": "Lundi",    "heure": "08h00 - 10h00"},
    {"id": 2,  "jour": "Lundi",    "heure": "10h30 - 12h30"},
    {"id": 3,  "jour": "Lundi",    "heure": "14h00 - 16h00"},
    {"id": 4,  "jour": "Lundi",    "heure": "16h30 - 18h30"},
    {"id": 5,  "jour": "Mardi",    "heure": "08h00 - 10h00"},
    {"id": 6,  "jour": "Mardi",    "heure": "10h30 - 12h30"},
    {"id": 7,  "jour": "Mardi",    "heure": "14h00 - 16h00"},
    {"id": 8,  "jour": "Mardi",    "heure": "16h30 - 18h30"},
    {"id": 9,  "jour": "Mercredi", "heure": "08h00 - 10h00"},
    {"id": 10, "jour": "Mercredi", "heure": "10h30 - 12h30"},
]


# ----------------------------------------------------------
# FONCTIONS UTILITAIRES
# ----------------------------------------------------------

def get_ue_par_code(code):
    """Retourne une UE à partir de son code."""
    for ue in unites_enseignement:
        if ue["code"] == code:
            return ue
    return None

def get_codes_ue():
    """Retourne la liste de tous les codes UE."""
    return [ue["code"] for ue in unites_enseignement]

def afficher_resume():
    """Affiche un résumé lisible du jeu de données."""
    print("=" * 55)
    print("       RÉSUMÉ DU JEU DE DONNÉES")
    print("=" * 55)
    print(f"  Nombre d'UE         : {len(unites_enseignement)}")
    print(f"  Nombre d'étudiants  : {len(etudiants)}")
    print(f"  Nombre de salles    : {len(salles)}")
    print(f"  Nombre de créneaux  : {len(creneaux)}")
    print(f"  Filières            : {', '.join(filieres)}")
    print()
    print("  UE disponibles :")
    for ue in unites_enseignement:
        type_s = "💻 labo" if ue["type_salle"] == "labo" else "🏫 std"
        print(f"    [{ue['code']}] {ue['nom'][:35]:<35} "
              f"| {ue['effectif']:>3} étudiants | {type_s}")
    print()
    print("  Salles disponibles :")
    for s in salles:
        type_s = "💻 labo" if s["type"] == "labo" else "🏫 std"
        print(f"    [{s['code']}] {s['nom']:<15} | cap. {s['capacite']:>4} | {type_s}")
    print("=" * 55)


if __name__ == "__main__":
    afficher_resume()
