"""
Gestion d'une Équipe de Football - Mode "Ultimate Team"
Programmation par Contraintes avec Google OR-Tools
"""
import sys

try:
    from ortools.sat.python import cp_model
except ImportError:
    print("Erreur: Le package ortools n'est pas installé.")
    sys.exit(1)

def main():
    # ==========================================
    # 1. PARAMÈTRES UTILISATEUR (À MODIFIER)
    # ==========================================
    DISPOSITIF_CHOISI = "4-3-3"
    BUDGET_MAX_M = 500  # Budget Maximum en Millions d'euros
    JOUEURS_INCONTOURNABLES = ["Zidane", "Messi"] # Joueurs forcés sur le terrain

    # ==========================================
    # 2. DÉFINITION DES TACTIQUES (POSTES FR)
    # ==========================================
    # G = Gardien, DC = Défenseur Central, DG/DD = Déf. Gauche/Droit
    # MDC = Milieu Défensif, MC = Milieu Central, MOC = Milieu Offensif
    # AG/AD = Ailier Gauche/Droit, BU = Buteur
    FORMATIONS = {
        "4-3-3": {"G": 1, "DC": 2, "DG": 1, "DD": 1, "MC": 3, "AG": 1, "AD": 1, "BU": 1},
        "4-4-2": {"G": 1, "DC": 2, "DG": 1, "DD": 1, "MC": 2, "AG": 1, "AD": 1, "BU": 2},
        "3-5-2": {"G": 1, "DC": 3, "MDC": 2, "MOC": 1, "AG": 1, "AD": 1, "BU": 2},
    }

    if DISPOSITIF_CHOISI not in FORMATIONS:
        print(f"Erreur: Le dispositif {DISPOSITIF_CHOISI} n'est pas reconnu.")
        return

    postes_requis = FORMATIONS[DISPOSITIF_CHOISI]
    liste_postes_uniques = list(postes_requis.keys())

    # ==========================================
    # 3. BASE DE DONNÉES DES JOUEURS
    # ==========================================
    # Format: Nom, [Postes Possibles], Note Globale, Valeur de Transfert (Millions €)
    joueurs_db = [
        ("Lloris", ["G"], 85, 10),
        ("Maignan", ["G"], 87, 45),
        ("Courtois", ["G"], 90, 60),
        
        ("Varane", ["DC"], 85, 35),
        ("Marquinhos", ["DC", "MDC"], 88, 65),
        ("Van Dijk", ["DC"], 89, 75),
        ("Ramos", ["DC", "DD"], 84, 10),
        ("Saliba", ["DC"], 86, 70),
        
        ("Hakimi", ["DD"], 84, 65),
        ("Walker", ["DD", "DC"], 85, 30),
        ("Hernandez", ["DG", "DC"], 84, 50),
        ("Davies", ["DG", "AG"], 85, 60),
        
        ("Kante", ["MDC", "MC"], 87, 20),
        ("Casemiro", ["MDC", "DC"], 89, 40),
        ("Zidane", ["MOC", "MC"], 96, 200),
        ("De Bruyne", ["MOC", "MC"], 91, 110),
        ("Bellingham", ["MC", "MOC"], 89, 130),
        ("Pedri", ["MC", "MOC"], 86, 90),
        ("Pogba", ["MC"], 84, 15),
        
        ("Mbappe", ["BU", "AG"], 92, 180),
        ("Vinicius", ["AG", "BU"], 89, 150),
        ("Messi", ["AD", "MOC", "BU"], 91, 50),
        ("Salah", ["AD"], 89, 80),
        ("Haaland", ["BU"], 91, 170),
        ("Benzema", ["BU"], 89, 30),
        ("Giroud", ["BU"], 83, 5),
        ("Griezmann", ["BU", "MOC", "MC"], 88, 50)
    ]

    # ==========================================
    # 4. INITIALISATION DU MODÈLE OR-TOOLS
    # ==========================================
    model = cp_model.CpModel()

    # Variables de décision: assigne[j_idx][poste] = 1 si le joueur joue à ce poste
    assigne = {}
    for j_idx, joueur in enumerate(joueurs_db):
        for poste in liste_postes_uniques:
            assigne[(j_idx, poste)] = model.NewBoolVar(f"{joueur[0]}_{poste}")

    # ==========================================
    # 5. CONTRAINTES (Le cœur de l'algorithme)
    # ==========================================
    
    # A. Un joueur ne peut être assigné qu'à un seul poste maximum (il ne peut pas se cloner)
    for j_idx in range(len(joueurs_db)):
        model.AddAtMostOne(assigne[(j_idx, poste)] for poste in liste_postes_uniques)

    # B. Le dispositif doit être parfaitement respecté (ex: exactement 2 DC)
    for poste, quantite_requise in postes_requis.items():
        model.Add(sum(assigne[(j_idx, poste)] for j_idx in range(len(joueurs_db))) == quantite_requise)

    # C. Un joueur ne peut jouer qu'à l'un de ses postes compatibles
    for j_idx, joueur in enumerate(joueurs_db):
        postes_compatibles = joueur[1]
        for poste in liste_postes_uniques:
            if poste not in postes_compatibles:
                # Interdiction de l'assigner à un poste qu'il ne sait pas jouer
                model.Add(assigne[(j_idx, poste)] == 0)

    # D. Fair-Play Financier (Valeur de transfert totale <= BUDGET_MAX_M)
    valeur_totale = sum(
        assigne[(j_idx, poste)] * joueurs_db[j_idx][3]
        for j_idx in range(len(joueurs_db))
        for poste in liste_postes_uniques
    )
    model.Add(valeur_totale <= BUDGET_MAX_M)

    # E. Joueurs incontournables (Ils doivent absolument être sur le terrain)
    for j_idx, joueur in enumerate(joueurs_db):
        if joueur[0] in JOUEURS_INCONTOURNABLES:
            model.Add(sum(assigne[(j_idx, poste)] for poste in liste_postes_uniques) == 1)

    # ==========================================
    # 6. OBJECTIF : MAXIMISER LA NOTE GLOBALE
    # ==========================================
    note_totale = sum(
        assigne[(j_idx, poste)] * joueurs_db[j_idx][2]
        for j_idx in range(len(joueurs_db))
        for poste in liste_postes_uniques
    )
    model.Maximize(note_totale)

    # ==========================================
    # 7. RÉSOLUTION ET AFFICHAGE
    # ==========================================
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    print(f"\n=== MODE ULTIMATE TEAM : DISPOSITIF {DISPOSITIF_CHOISI} ===")
    print(f"Budget Max : {BUDGET_MAX_M} M€ | Joueurs forcés : {', '.join(JOUEURS_INCONTOURNABLES)}\n")

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        valeur_utilisee = 0
        note_equipe = 0
        
        # Affichage structuré par poste pour que ce soit lisible
        for poste in liste_postes_uniques:
            print(f"-- {poste} --")
            for j_idx, joueur in enumerate(joueurs_db):
                if solver.Value(assigne[(j_idx, poste)]) == 1:
                    nom = joueur[0]
                    note = joueur[2]
                    valeur = joueur[3]
                    print(f"   {nom:12} | Note: {note} | Valeur: {valeur} M€")
                    valeur_utilisee += valeur
                    note_equipe += note
        
        print("\n" + "="*40)
        print(f"Note Totale du 11 de départ : {note_equipe}")
        print(f"Coût Total (Transfert)      : {valeur_utilisee} M€ / {BUDGET_MAX_M} M€")
        
        if status == cp_model.OPTIMAL:
            print("\n-> Solution OPTIMALE trouvée (Meilleure combinaison possible !)")
    else:
        print("-> AUCUNE SOLUTION ! Le budget est peut-être trop faible ou les joueurs forcés sont incompatibles avec la tactique.")

if __name__ == "__main__":
    main()