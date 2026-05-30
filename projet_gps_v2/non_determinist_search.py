"""
Projet GPS - Temara, Maroc (Version 2)
Fichier : non_determinist_search.py

Algorithme : Recherche Non-Déterministe
"""

from collections import deque
import random

class AlgorithmeNonDeterministe:
    """
    C'est EXACTEMENT le même algorithme que BFS (il utilise une File FIFO).
    La SEULE différence est qu'à chaque intersection, l'ordre dans lequel
    toutes les connexions sont examinées est MÉLANGÉ AU HASARD.
    
    Résultat : S'il y a plusieurs chemins possibles, l'algorithme 
    n'empruntera jamais le même au cours des exécutions (et l'animation
    sera différente à chaque fois).
    """
    
    def __init__(self, ville):
        self.ville = ville
        self.noeuds_visites = 0
        self.iterations = 0
        
        # Pour la visualisation web, on enregistre chaque étape
        self.historique_etapes = []

    def rechercher(self, depart, arrivee):
        self.noeuds_visites = 0
        self.iterations = 0
        self.historique_etapes = []
        
        file = deque([(depart, [depart], 0)])
        visites = set()
        
        print(f"\n🎲 Lancement Non-Déterministe : {self.ville.get_nom(depart)} -> {self.ville.get_nom(arrivee)}")

        while file:
            self.iterations += 1
            noeud_actuel, chemin_actuel, distance_actuelle = file.popleft()
            
            # Sauvegarde pour l'animation
            self.historique_etapes.append({
                "iteration": self.iterations,
                "action": "exploration",
                "noeud": noeud_actuel,
                "file_attente": [n[0] for n in file],
                "visites": list(visites),
                "distance_parcourue": round(distance_actuelle, 3)
            })

            if noeud_actuel == arrivee:
                print(f"✅ ARRIVÉE TROUVÉE ! Iterations: {self.iterations}, Distance: {distance_actuelle} km")
                
                self.historique_etapes.append({
                    "iteration": self.iterations,
                    "action": "succes",
                    "chemin_final": chemin_actuel,
                    "distance_finale": round(distance_actuelle, 3)
                })
                
                return {
                    "chemin": chemin_actuel, 
                    "distance": distance_actuelle, 
                    "stats": {"iterations": self.iterations, "noeuds_visites": self.noeuds_visites}
                }
            
            if noeud_actuel not in visites:
                visites.add(noeud_actuel)
                self.noeuds_visites += 1
                
                # --- LA MAGIE EST ICI ---
                # 1. On récupère les voisins sous forme de vraie liste
                voisins = list(self.ville.get_voisins(noeud_actuel))
                
                # 2. On les mélange AU HASARD !
                random.shuffle(voisins) 
                
                # Le reste de la boucle est 100% identique à BFS
                for voisin, distance_route in voisins:
                    if voisin not in visites:
                        nouveau_chemin = chemin_actuel + [voisin]
                        nouvelle_distance = distance_actuelle + distance_route
                        file.append((voisin, nouveau_chemin, nouvelle_distance))
                        
        print("❌ AUCUN CHEMIN TROUVÉ.")
        return None
