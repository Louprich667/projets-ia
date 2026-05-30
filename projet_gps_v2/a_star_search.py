"""
Projet GPS - Temara, Maroc (Version 2)
Fichier : a_star_search.py

Algorithme : A* (A-Etoile) avec Branch & Bound et Suppression
"""

import heapq
from graphe import GrapheTemara

class AlgorithmeAStar:
    """
    A* (A-Etoile) - Le Stratège (L'algorithme de Google Maps)
    
    Théorie :
    C'est le sommet des algorithmes de recherche !
    Il combine BFS (qui explore prudemment mais est lent) ET Greedy 
    (qui va vite vers l'objectif mais n'est pas optimal).
    
    À chaque carrefour, il calcule f(n) = g(n) + h(n)
    - g(n) : Distance RÉELLE parcourue pour arriver depuis le départ.
    - h(n) : Distance estimée (vol d'oiseau) jusqu'à l'arrivée (Heuristique).
    
    La demande de la prof comporte deux points clés sur A* :
    
    1. BRANCH & BOUND (Séparation et Évaluation) : 
       On tient un carnet (meilleur_g_scores). Si on trouve une deuxième 
       route pour aller à la Gare, on ne l'explore "Branch" QUE si elle 
       est PLUS COURTE (g) que celle qu'on avait déjà trouvée "Bound".
       
    2. SUPPRESSION : 
       Une fois qu'un Noeud est extrait de la file et analysé ("Fermé"), on
       est mathématiquement sûr d'avoir trouvé le chemin le plus court pur y aller.
       On l'efface (le Supprime) mentalement du réseau et on n'y retournera JAMAIS.
    """
    
    def __init__(self, ville):
        self.ville = ville
        self.noeuds_visites = 0
        self.iterations = 0
        self.historique_etapes = []

    def rechercher(self, depart, arrivee):
        self.noeuds_visites = 0
        self.iterations = 0
        self.historique_etapes = []
        
        # Le compteur sert juste en cas d'égalité sur le f(n) : 
        # Si deux trajets valent 5km, Python va comparer le compteur pour savoir lequel prendre
        compteur = 0 
        
        # Dictionnaire pour BRANCH & BOUND (Les "Bounds" ou Limites).
        # On y note le MEILLEUR coût "g(n)" jamais trouvé par lieu.
        meilleur_g_scores = {depart: 0}
        
        # FILE DE PRIORITÉ triée automatiquement par f(n).
        # Format du Tuple : (f_n, compteur, distance_reelle_g_n, nom_noeud, historique_chemin)
        h_depart = self.ville.calculer_distance(depart, arrivee)
        file_priorite = []
        heapq.heappush(file_priorite, (h_depart, compteur, 0, depart, [depart]))
        
        # Ensemble pour la SUPPRESSION (La liste des Noeuds "Fermés", qu'on oublie à tout jamais)
        fermes = set()
        
        print(f"\n🌟 Lancement A* avec B&B et Suppression : {self.ville.get_nom(depart)} -> {self.ville.get_nom(arrivee)}")

        while file_priorite:
            self.iterations += 1
            
            # --- ÉTAPE A : Extraire LE MEILLEUR noeud depuis la file (plus petit f(n)) ---
            f_actuel, _, g_actuel, noeud_actuel, chemin_actuel = heapq.heappop(file_priorite)
            
            # --- LE MÉCANISME DE SUPPRESSION (PARTIE 1) ---
            # Si on sort un noeud de la file qu'on a DÉJÀ FERMÉ avant, on le supprime (ignore) 
            if noeud_actuel in fermes:
                continue
            
            # Sauvegarde pour l'animation Web
            self.historique_etapes.append({
                "iteration": self.iterations,
                "action": "exploration",
                "noeud": noeud_actuel,
                "file_attente": [n[3] for n in file_priorite],
                
                # IMPORTANT : Dans l'animation, les ronds mauves seront les noeuds DÉFINITIVEMENT FERMÉS
                "visites": list(fermes), 
                "distance_parcourue": round(g_actuel, 3)
            })

            # --- ÉTAPE B : Ai-je trouvé la destination ? ---
            if noeud_actuel == arrivee:
                print(f"✅ ARRIVÉE TROUVÉE (Optimal garanti) ! Iterations: {self.iterations}, Distance absolue: {g_actuel} km")
                
                self.historique_etapes.append({
                    "iteration": self.iterations,
                    "action": "succes",
                    "chemin_final": chemin_actuel,
                    "distance_finale": round(g_actuel, 3)
                })
                
                return {
                    "chemin": chemin_actuel, 
                    "distance": round(g_actuel, 3), 
                    "stats": {"iterations": self.iterations, "noeuds_visites": len(fermes)}
                }
            
            # --- LE MÉCANISME DE SUPPRESSION (PARTIE 2) ---
            # On vient de le traiter, c'est bon, on verrouille la porte à double tour.
            fermes.add(noeud_actuel)
            self.noeuds_visites += 1
            
            # --- ÉTAPE D : Explorer les voisins ---
            voisins = self.ville.get_voisins(noeud_actuel)
            for voisin, distance_route in voisins:
                
                # --- LE MÉCANISME DE SUPPRESSION (PARTIE 3) ---
                if voisin in fermes:
                    continue  # Si c'est fermé, on ne perd pas une milliseconde à calculer.
                    
                nouveau_g = g_actuel + distance_route
                
                # --- LE MÉCANISME DE BRANCH & BOUND ---
                # "Je crée la Branche si et seulement si c'est la meilleure Bound"
                # (Si le voisin n'a jamais été découvert, ou si ma nouvelle distance g est PLUS PETITE que l'ancienne)
                if (voisin not in meilleur_g_scores) or (nouveau_g < meilleur_g_scores[voisin]):
                    
                    # On met à jour le carnet record (Bound)
                    meilleur_g_scores[voisin] = nouveau_g
                    
                    # On calcule f(n) = g(n) + h(n)
                    h_voisin = self.ville.calculer_distance(voisin, arrivee)
                    f_voisin = nouveau_g + h_voisin
                    
                    compteur += 1
                    nouveau_chemin = chemin_actuel + [voisin]
                    
                    # On l'ajoute à la file de priorité, trié par le Dieu f(n)
                    heapq.heappush(file_priorite, (f_voisin, compteur, nouveau_g, voisin, nouveau_chemin))
                        
        print("❌ AUCUN CHEMIN TROUVÉ.")
        return None
