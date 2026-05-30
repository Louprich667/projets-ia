"""
Projet GPS - Temara, Maroc (Version 2)
Fichier : hill_climbing_search.py

Algorithme : Hill Climbing Search (Escalade de Colline)
"""

from graphe import GrapheTemara

class AlgorithmeHillClimbing:
    """
    Hill Climbing - Le "Têtu"
    
    Théorie :
    L'algorithme avance un pas à la fois. À chaque intersection, il regarde 
    uniquement ses voisins immédiats, et choisit d'avancer vers celui qui le 
    rapproche le plus du but à vol d'oiseau (le plus petit h(n)). 
    
    LA GROSSE DIFFÉRENCE : Contrairement à Greedy ou BFS, Hill Climbing 
    ne garde AUCUNE liste d'attente (pas de mémoire des autres chemins). 
    S'il s'engage dans un cul-de-sac où tous les chemins l'éloignent de l'arrivée, 
    il refuse de revenir en arrière et plante complètement (Minimum Local).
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
        
        actuel = depart
        chemin_actuel = [depart]
        distance_actuelle = 0
        
        visites = {depart}
        
        print(f"\n🧗 Lancement Hill Climbing : {self.ville.get_nom(depart)} -> {self.ville.get_nom(arrivee)}")

        while actuel != arrivee:
            self.iterations += 1
            
            # Sauvegarde pour l'animation Web
            self.historique_etapes.append({
                "iteration": self.iterations,
                "action": "exploration",
                "noeud": actuel,
                "file_attente": [], # Hill Climbing n'a AUCUNE file d'attente !
                "visites": list(visites),
                "distance_parcourue": round(distance_actuelle, 3)
            })

            meilleur_voisin = None
            meilleur_h = float('inf') # On cherche le plus petit chiffre
            meilleur_distance_route = 0
            
            # On regarde les voisins immédiats
            voisins = self.ville.get_voisins(actuel)
            
            for voisin, distance_route in voisins:
                if voisin not in visites:
                    # h(n) = distance pure à vol d'oiseau
                    h_voisin = self.ville.calculer_distance(voisin, arrivee)
                    
                    # On ne garde que LE meilleur voisin
                    if h_voisin < meilleur_h:
                        meilleur_h = h_voisin
                        meilleur_voisin = voisin
                        meilleur_distance_route = distance_route

            # Situation d'échec typique du Hill Climbing !
            # S'il n'y a plus aucun chemin qui n'a pas déjà été visité, 
            # il est bloqué car il a effacé de sa mémoire les intersections précédentes.
            if meilleur_voisin is None:
                print(f"❌ ÉCHEC CRITIQUE : Bloqué dans un 'minimum local' à {self.ville.get_nom(actuel)}.")
                print("L'algorithme refuse de faire demi-tour ou de revenir à la dernière intersection.")
                
                # Petite astuce pour montrer où l'animation s'arrête en pleine erreur
                self.historique_etapes.append({
                    "iteration": self.iterations,
                    "action": "exploration",
                    "noeud": actuel,
                    "file_attente": [],
                    "visites": list(visites),
                    "distance_parcourue": round(distance_actuelle, 3)
                })
                
                return None

            # On avance vers le meilleur voisin de manière DÉFINITIVE
            visites.add(meilleur_voisin)
            self.noeuds_visites += 1
            
            chemin_actuel.append(meilleur_voisin)
            distance_actuelle += meilleur_distance_route
            
            actuel = meilleur_voisin

        # Fin avec succès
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
