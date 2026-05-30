"""
Projet GPS - Temara, Maroc (Version 2)
Fichier : bfs.py

Ce fichier s'occupe UNIQUEMENT de l'Algorithme de BFS.
"""
#bfs = retire premier element a gauche de la fille 
from collections import deque
from graphe import GrapheTemara

class AlgorithmeBFS:
    
    def __init__(self, ville):#le ville en parametre c est pour le  garder  en attribut de notre objet
        self.ville = ville
        self.noeuds_visites = 0 # juste pour que les deux variable noeuds visités et iterations existent dans la memoir a chaque instance de l'objet 
        self.iterations = 0
        
        # Pour la visualisation web, on va enregistrer chaque étape :
        self.historique_etapes = []

    def rechercher(self, depart, arrivee):
        # 1. Remise à zéro
        self.noeuds_visites = 0
        self.iterations = 0
        self.historique_etapes = []
        
        # 2. La FILE (Queue)
        # Chaque élément dans la file est un tuple : (noeud_où_je_suis, chemin_pris, distance_parcourue)
        #deque liste d'attente native importer de collections va nous oermettre d'enlever des elements a gauche grace a popleft et ajouter des elements a droite grace a append"
        file = deque([(depart, [depart], 0)]) #une liste qui contient un tuple de 3 element , le noeufs actuel , le chemin parcourus , et le km , qui est a 0 vu que c est juste pour la preparation de notre liste fifo 
        
        # 3. L'ensemble des visités (pour ne pas tourner en rond)
        visites = set()# ensemble sui permet de stocker les noeuds deja visités et evite les boucles ininies , touver dans un ensemble set est instantané donc O(1) contrairement a dans une liste ou c est du O(n)
        
        print(f"\n🔍 Lancement de BFS : {self.ville.get_nom(depart)} -> {self.ville.get_nom(arrivee)}") # remplacer le nom technique par le nom propre disponible dans le graph 
        print("=" * 60)

        # 4. La Boucle Principale
        while file:
            self.iterations += 1
            
            # --- ÉTAPE A : Retirer le PREMIER élément de la file (FIFO) ---
            noeud_actuel, chemin_actuel, distance_actuelle = file.popleft()#representre la liste file
            
            # Sauvegarde pour la visualisation
            self.historique_etapes.append({#une sauvegarde de la situation actuelle , qui va etre transforme en json et utiliser par le javascript pour la visualisation
                "iteration": self.iterations,
                "action": "exploration",
                "noeud": noeud_actuel,
                "file_attente": [n[0] for n in file],
                "visites": list(visites),
                "distance_parcourue": round(distance_actuelle, 3)
            })

            # --- ÉTAPE B : Ai-je trouvé la destination ? ---
            if noeud_actuel == arrivee:
                print(f"✅ ARRIVÉE TROUVÉE ! Iterations: {self.iterations}, Distance: {distance_actuelle} km")
                
                # Sauvegarde du succès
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
            
            # --- ÉTAPE C : Marquer comme visité ---
            if noeud_actuel not in visites:#regarder si le noeuds actuel n est pas deja dans le set

                visites.add(noeud_actuel)
                self.noeuds_visites += 1
                
                # --- ÉTAPE D : Explorer les voisins ---
                voisins = self.ville.get_voisins(noeud_actuel)#r
                for voisin, distance_route in voisins:
                    if voisin not in visites:
                        # On crée le nouveau chemin complet
                        nouveau_chemin = chemin_actuel + [voisin]
                        nouvelle_distance = distance_actuelle + distance_route
                        
                        # On ajoute le voisin à la FIN de la file
                        file.append((voisin, nouveau_chemin, nouvelle_distance))
                        
        print("❌ AUCUN CHEMIN TROUVÉ.")
        return None

# Test rapide quand on exécute bfs.py
if __name__ == "__main__":
    ville = GrapheTemara()
    algo_bfs = AlgorithmeBFS(ville)
    
    # On teste par exemple de la Gare -> Harhoura
    resultat = algo_bfs.rechercher("gare_temara", "plage_harhoura")
    
    if resultat:
        print("\nLe chemin final est :")
        for lieu in resultat["chemin"]:
            print(" -> " + ville.get_nom(lieu)) 
