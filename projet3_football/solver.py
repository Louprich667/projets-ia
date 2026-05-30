"""
Ce fichier contient UNIQUEMENT la logique mathématique (L'intelligence artificielle).
C'est ce fichier que tu devras expliquer à ton professeur.
"""
from ortools.sat.python import cp_model

# ============================================================
# 1. BASE DE DONNÉES DES JOUEURS (50+ joueurs)
# Format : (Nom, [Postes], Note, Valeur_M€, Club, Âge, Nationalité)
# ============================================================
JOUEURS_DB = [
    # --- GARDIENS ---
    ("Lloris",       ["G"],              85, 10,  "Tottenham",   39, "FR"),
    ("Maignan",      ["G"],              87, 45,  "Milan AC",    29, "FR"),
    ("Courtois",     ["G"],              90, 60,  "Real Madrid", 32, "BE"),
    ("Donnarumma",   ["G"],              87, 50,  "PSG",         25, "IT"),
    ("Ter Stegen",   ["G"],              88, 40,  "Barcelone",   32, "DE"),

    # --- DÉFENSEURS CENTRAUX ---
    ("Varane",       ["DC"],             85, 35,  "Man United",  31, "FR"),
    ("Marquinhos",   ["DC", "MDC"],      88, 65,  "PSG",         30, "BR"),
    ("Van Dijk",     ["DC"],             89, 75,  "Liverpool",   33, "NL"),
    ("Ramos",        ["DC", "DD"],       84, 10,  "PSG",         38, "ES"),
    ("Saliba",       ["DC"],             86, 70,  "Arsenal",     23, "FR"),
    ("Koundé",       ["DC", "DD"],       85, 60,  "Barcelone",   25, "FR"),
    ("Upamecano",    ["DC"],             83, 45,  "Bayern",      25, "FR"),
    ("Bastoni",      ["DC"],             86, 65,  "Inter Milan", 25, "IT"),
    ("Piqué",        ["DC"],             83, 5,   "Barcelone",   37, "ES"),

    # --- LATÉRAUX ---
    ("Hakimi",       ["DD"],             84, 65,  "PSG",         25, "MA"),
    ("Walker",       ["DD", "DC"],       85, 30,  "Man City",    34, "EN"),
    ("Hernandez",    ["DG", "DC"],       84, 50,  "Milan AC",    28, "FR"),
    ("Davies",       ["DG", "AG"],       85, 60,  "Bayern",      23, "CA"),
    ("Cancelo",      ["DD", "DG"],       85, 55,  "Barcelone",   30, "PT"),
    ("Alexander-Arnold", ["DD"],         86, 80,  "Liverpool",   25, "EN"),

    # --- MILIEUX DÉFENSIFS ---
    ("Kanté",        ["MDC", "MC"],      87, 20,  "Chelsea",     33, "FR"),
    ("Casemiro",     ["MDC", "DC"],      89, 40,  "Real Madrid", 32, "BR"),
    ("Tchouaméni",   ["MDC", "MC"],      84, 80,  "Real Madrid", 24, "FR"),
    ("Rice",         ["MDC", "MC"],      86, 100, "Arsenal",     25, "EN"),

    # --- MILIEUX CENTRAUX ---
    ("Zidane",       ["MOC", "MC"],      96, 200, "Real Madrid", 52, "FR"),
    ("De Bruyne",    ["MOC", "MC"],      91, 110, "Man City",    33, "BE"),
    ("Bellingham",   ["MC", "MOC"],      89, 130, "Real Madrid", 21, "EN"),
    ("Pedri",        ["MC", "MOC"],      86, 90,  "Barcelone",   21, "ES"),
    ("Pogba",        ["MC"],             84, 15,  "Juventus",    31, "FR"),
    ("Gavi",         ["MC", "MDC"],      83, 60,  "Barcelone",   20, "ES"),
    ("Valverde",     ["MC", "DD"],       87, 100, "Real Madrid", 25, "UY"),
    ("Camavinga",    ["MC", "MDC","DG"], 83, 70,  "Real Madrid", 21, "FR"),

    # --- MILIEUX OFFENSIFS ---
    ("Messi",        ["AD","MOC","BU"],  91, 50,  "Inter Miami", 37, "AR"),
    ("Griezmann",    ["BU","MOC","MC"],  88, 50,  "Atletico",    33, "FR"),
    ("Bruno Fernandes",["MOC","MC"],     88, 75,  "Man United",  29, "PT"),

    # --- AILIERS ---
    ("Mbappé",       ["BU", "AG"],       92, 180, "Real Madrid", 25, "FR"),
    ("Vinicius",     ["AG", "BU"],       89, 150, "Real Madrid", 24, "BR"),
    ("Salah",        ["AD"],             89, 80,  "Liverpool",   32, "EG"),
    ("Dembélé",      ["AD", "AG"],       85, 60,  "PSG",         27, "FR"),
    ("Sané",         ["AG", "AD"],       84, 50,  "Bayern",      28, "DE"),
    ("Raphinha",     ["AD", "AG"],       84, 55,  "Barcelone",   27, "BR"),
    ("Lamine Yamal", ["AD", "AG"],       82, 90,  "Barcelone",   17, "ES"),

    # --- BUTEURS ---
    ("Haaland",      ["BU"],             91, 170, "Man City",    24, "NO"),
    ("Benzema",      ["BU"],             89, 30,  "Al-Ittihad",  36, "FR"),
    ("Giroud",       ["BU"],             83, 5,   "Milan AC",    37, "FR"),
    ("Lewandowski",  ["BU"],             88, 30,  "Barcelone",   35, "PL"),
    ("Icardi",       ["BU"],             82, 15,  "Galatasaray", 31, "AR"),
    ("Maxi López",   ["BU", "AG"],       72, 2,   "Sampdoria",   40, "AR"),
    ("Kane",         ["BU", "MOC"],      90, 100, "Bayern",      31, "EN"),
    ("Osimhen",      ["BU"],             87, 110, "Napoli",      25, "NG"),
]

# ============================================================
# 2. FORMATIONS DISPONIBLES
# ============================================================
FORMATIONS = {
    "4-3-3": {"G": 1, "DC": 2, "DG": 1, "DD": 1, "MC": 3, "AG": 1, "AD": 1, "BU": 1},
    "4-4-2": {"G": 1, "DC": 2, "DG": 1, "DD": 1, "MC": 2, "AG": 1, "AD": 1, "BU": 2},
    "3-5-2": {"G": 1, "DC": 3, "MDC": 2, "MOC": 1, "AG": 1, "AD": 1, "BU": 2},
}

# ============================================================
# 3. EXCLUSIONS MUTUELLES (Vrais conflits du monde du football)
# ============================================================
EXCLUSIONS = [
    ("Icardi", "Maxi López",  "Icardi a volé la femme de Maxi López, son ancien coéquipier."),
    ("Benzema", "Giroud",     "Benzema a comparé Giroud à un 'karting', lui-même à une 'F1'."),
    ("Ramos", "Piqué",        "Rivalité historique Real Madrid / Barcelone."),
]

# ============================================================
# 4. CONSTANTES DE CONTRAINTES
# ============================================================
MAX_JOUEURS_MEME_CLUB = 2
MIN_JOUEURS_U23 = 2
AGE_JEUNE = 23
MIN_JOUEURS_NATIONAUX = 4
NATIONALITE_LOCALE = "FR"


# ============================================================
# 5. FONCTION PRINCIPALE DU SOLVEUR (8 contraintes)
# ============================================================
def resoudre_equipe(dispositif_choisi, budget_max_m, joueurs_incontournables, relation_bg="ennemis"):
    """
    Résout le problème de sélection d'équipe avec OR-Tools.
    Retourne un dictionnaire contenant l'équipe optimale ou une erreur.
    """
    if dispositif_choisi not in FORMATIONS:
        return {"erreur": "Formation inconnue."}

    postes_requis = FORMATIONS[dispositif_choisi]
    liste_postes = list(postes_requis.keys())

    # --- MODÈLE ---
    model = cp_model.CpModel()

    # --- VARIABLES DE DÉCISION ---
    # assigne[(j, p)] = 1 si le joueur j est assigné au poste p
    assigne = {}
    for j_idx in range(len(JOUEURS_DB)):
        for poste in liste_postes:
            assigne[(j_idx, poste)] = model.NewBoolVar(
                f"var_{JOUEURS_DB[j_idx][0]}_{poste}"
            )

    # --- CONTRAINTE A : Unicité spatiale ---
    # Un joueur ne peut occuper qu'un seul poste à la fois
    for j_idx in range(len(JOUEURS_DB)):
        model.AddAtMostOne(assigne[(j_idx, p)] for p in liste_postes)

    # --- CONTRAINTE B : Remplir le dispositif ---
    # Le nombre de joueurs à chaque poste doit correspondre à la formation
    for poste, qte in postes_requis.items():
        model.Add(
            sum(assigne[(j, poste)] for j in range(len(JOUEURS_DB))) == qte
        )

    # --- CONTRAINTE C : Aptitude au poste ---
    # Un joueur ne peut jouer qu'aux postes qu'il maîtrise
    for j_idx, joueur in enumerate(JOUEURS_DB):
        postes_ok = joueur[1]
        for poste in liste_postes:
            if poste not in postes_ok:
                model.Add(assigne[(j_idx, poste)] == 0)

    # --- CONTRAINTE D : Fair-Play Financier ---
    # La valeur totale des 11 titulaires ne doit pas dépasser le budget
    model.Add(
        sum(assigne[(j, p)] * JOUEURS_DB[j][3]
            for j in range(len(JOUEURS_DB))
            for p in liste_postes)
        <= budget_max_m
    )

    # --- CONTRAINTE E : Joueurs forcés ---
    for j_idx, joueur in enumerate(JOUEURS_DB):
        if joueur[0] in joueurs_incontournables:
            model.Add(
                sum(assigne[(j_idx, p)] for p in liste_postes) == 1
            )

    # --- CONTRAINTE F : Max 2 joueurs du même club ---
    clubs = list(set(j[4] for j in JOUEURS_DB))
    for club in clubs:
        joueurs_club = [i for i, j in enumerate(JOUEURS_DB) if j[4] == club]
        if len(joueurs_club) >= 3:
            model.Add(
                sum(assigne[(j, p)]
                    for j in joueurs_club
                    for p in liste_postes)
                <= MAX_JOUEURS_MEME_CLUB
            )

    # --- CONTRAINTE G : Minimum 2 joueurs U23 (Jeunes Talents) ---
    joueurs_jeunes = [i for i, j in enumerate(JOUEURS_DB) if j[5] <= AGE_JEUNE]
    model.Add(
        sum(assigne[(j, p)]
            for j in joueurs_jeunes
            for p in liste_postes)
        >= MIN_JOUEURS_U23
    )

    # --- CONTRAINTE H : Exclusion mutuelle (Conflits de vestiaire) ou Inclusion ---
    noms_vers_idx = {j[0]: i for i, j in enumerate(JOUEURS_DB)}
    for nom_a, nom_b, _ in EXCLUSIONS:
        if nom_a in noms_vers_idx and nom_b in noms_vers_idx:
            idx_a = noms_vers_idx[nom_a]
            idx_b = noms_vers_idx[nom_b]
            
            if nom_a == "Benzema" and nom_b == "Giroud":
                if relation_bg == "ennemis":
                    model.Add(
                        sum(assigne[(idx_a, p)] for p in liste_postes)
                        + sum(assigne[(idx_b, p)] for p in liste_postes)
                        <= 1
                    )
                else: # amis
                    model.Add(
                        sum(assigne[(idx_a, p)] for p in liste_postes)
                        == sum(assigne[(idx_b, p)] for p in liste_postes)
                    )
            else:
                model.Add(
                    sum(assigne[(idx_a, p)] for p in liste_postes)
                    + sum(assigne[(idx_b, p)] for p in liste_postes)
                    <= 1
                )

    # --- CONTRAINTE I : Quota national (min 4 Français) ---
    joueurs_nationaux = [i for i, j in enumerate(JOUEURS_DB) if j[6] == NATIONALITE_LOCALE]
    model.Add(
        sum(assigne[(j, p)]
            for j in joueurs_nationaux
            for p in liste_postes)
        >= MIN_JOUEURS_NATIONAUX
    )

    # --- OBJECTIF : Maximiser la note globale ---
    model.Maximize(
        sum(assigne[(j, p)] * JOUEURS_DB[j][2]
            for j in range(len(JOUEURS_DB))
            for p in liste_postes)
    )

    # --- RÉSOLUTION ---
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        equipe = []
        for poste in liste_postes:
            for j_idx, joueur in enumerate(JOUEURS_DB):
                if solver.Value(assigne[(j_idx, poste)]) == 1:
                    equipe.append({
                        "nom": joueur[0], "poste": poste,
                        "note": joueur[2], "valeur": joueur[3],
                        "club": joueur[4], "age": joueur[5],
                        "nationalite": joueur[6]
                    })
        cout = sum(j["valeur"] for j in equipe)
        return {
            "succes": True,
            "note_totale": int(solver.ObjectiveValue()),
            "cout_total": cout,
            "equipe": equipe
        }
    else:
        return {
            "succes": False,
            "erreur": "Aucune solution trouvée. Essayez d'augmenter le budget ou de retirer des joueurs forcés."
        }
