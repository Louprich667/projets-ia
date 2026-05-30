"""
Projet GPS - Temara, Maroc (Version 2)
Fichier : greedy_search.py

Algorithme : Greedy Search (Recherche Gloutonne)
"""

import heapq
from graphe import GrapheTemara

class AlgorithmeGreedy:
    """
    Greedy Search - Le "Mec Pressé"
    
    Théorie :
    L'algorithme utilise une "File de Priorité".
    Contrairement à BFS qui regarde tout autour de lui dans tous les sens,
    Greedy regarde la carte et dit : "Je dois aller à la plage. Parmi les routes 
    devant moi, laquelle pointe le plus vers la plage en ligne droite ?"
    
    Il utilise une fonction Heuristique h(n) = distance à vol d'oiseau.
    Il choisit TOUJOURS d'explorer en premier le voisin où le h(n) est le plus petit.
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
        
        # FILE DE PRIORITÉ : Elle trie automatiquement le plus petit élément en premier !
        # Format : (h_n, distance_parcourue, nom_noeud, historique_chemin)
        h_depart = self.ville.calculer_distance(depart, arrivee)
        file_priorite = []
        heapq.heappush(file_priorite, (h_depart, 0, depart, [depart]))
        
        visites = set()
        
        print(f"\n🏃 Lancement Greedy Search : {self.ville.get_nom(depart)} -> {self.ville.get_nom(arrivee)}")

        while file_priorite:
            self.iterations += 1
            
            # --- ÉTAPE A : Extraire LE MEILLEUR noeud (celui avec le plus petit h) ---
            h_actuel, distance_actuelle, noeud_actuel, chemin_actuel = heapq.heappop(file_priorite)
            
            # Sauvegarde pour l'animation Web
            self.historique_etapes.append({
                "iteration": self.iterations,
                "action": "exploration",
                "noeud": noeud_actuel,
                "file_attente": [n[2] for n in file_priorite], # Extrait juste les noeuds
                "visites": list(visites),
                "distance_parcourue": round(distance_actuelle, 3)
            })

            # --- ÉTAPE B : Ai-je trouvé la destination ? ---
            if noeud_actuel == arrivee:
                print(f"✅ ARRIVÉE TROUVÉE ! Iterations: {self.iterations}, Distance parcourue: {distance_actuelle} km")
                
                self.historique_etapes.append({
                    "iteration": self.iterations,
                    "action": "succes",
                    "chemin_final": chemin_actuel,
                    "distance_finale": round(distance_actuelle, 3)
                })
                
                return {
                    "chemin": chemin_actuel, 
                    "distance": round(distance_actuelle, 3), 
                    "stats": {"iterations": self.iterations, "noeuds_visites": self.noeuds_visites}
                }
            
            # --- ÉTAPE C : Marquer comme visité ---
            if noeud_actuel not in visites:
                visites.add(noeud_actuel)
                self.noeuds_visites += 1
                
                # --- ÉTAPE D : Explorer les voisins et calculer leur h(n) ---
                voisins = self.ville.get_voisins(noeud_actuel)
                for voisin, distance_route in voisins:
                    if voisin not in visites:
                        nouveau_chemin = chemin_actuel + [voisin]
                        nouvelle_distance = distance_actuelle + distance_route
                        
                        # CALCUL DE L'HEURISTIQUE h(n) : Distance à vol d'oiseau jusqu'à Harhoura par exemple
                        h_voisin = self.ville.calculer_distance(voisin, arrivee)
                        
                        # On ajoute le voisin dans la file de priorité.
                        # Grâce à 'heapq', Python le trie AUTOMATIQUEMENT à la bonne place !
                        heapq.heappush(file_priorite, (h_voisin, nouvelle_distance, voisin, nouveau_chemin))
                        
        print("❌ AUCUN CHEMIN TROUVÉ.")
        return None
