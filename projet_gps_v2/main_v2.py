"""
Projet GPS - Temara, Maroc (Version 2)
Fichier : main_v2.py

Fichier pour lancer les tests interactifs de la v2.
"""

from graphe import GrapheTemara
from bfs import AlgorithmeBFS
from non_determinist_search import AlgorithmeNonDeterministe
from greedy_search import AlgorithmeGreedy
from hill_climbing_search import AlgorithmeHillClimbing
from a_star_search import AlgorithmeAStar
from visualisation import generer_page_web
import webbrowser #pour ouvrir directement dans le navigateur   
import os #pour trouver le file sur ma machine 

def afficher_menu_lieux(ville):#fonction qui me permet d'afficher la liste de noeuds dans 
    print("\nVoici les lieux disponibles :")
    lieux_liste = list(ville.coordonnees.keys())#je recupere toutes les keys 
    for i, lieu_id in enumerate(lieux_liste):#i recupere l index et lieu_id recupere le nom technique 
        nom = ville.get_nom(lieu_id)
        if i % 2 == 0:
            print(f"{i+1:2d}. {nom:<30}", end="")#pour que les noms dont les index sont paires commencent tous a 30 chaines de caracteres en commencent par la droite 
        else:
            print(f"{i+1:2d}. {nom}")
    print("\n")
    return lieux_liste # je rencoie la liste au main pour permettre au main plus tard de faire la convertion index choisis into nom technique du noeud

def main():
    ville = GrapheTemara() #instanciation de l'objet Graphe Temara (notre grape) 
    
    print("="*60)
    print("  🗺️   SYSTÈME GPS - TEMARA (Version Interactive)")
    print("="*60)
    
    # Choix Algo
    print("\n[ ALGORITHMES ]")
    print("1. BFS (Recherche en Largeur)")
    print("2. Recherche Non-Déterministe (Aléatoire)")
    print("3. Greedy Search (Heuristique Gloutonne)")
    print("4. Hill Climbing (Escalade de Colline)")
    print("5. A* avec Branch & Bound + Suppression (Optimal)")
    
    try:#bloc de securité
        choix_algo = int(input("\n⚙️ Choisis l'algorithme (1-5) : "))
    except ValueError:
        choix_algo = 1

    # Choix Villes
    print("\n[ DÉPART ET ARRIVÉE ]")
    lieux = afficher_menu_lieux(ville)
    
    try:
        idx_depart = int(input("➡️ Choisis le numéro de ton point de DÉPART : ")) - 1
        idx_arrivee = int(input("🏁 Choisis le numéro de ta DESTINATION : ")) - 1
        depart = lieux[idx_depart]
        arrivee = lieux[idx_arrivee]
    except (ValueError, IndexError):
        print("❌ Choix invalide ! On va utiliser Gare -> Plage par défaut.")
        depart = "gare_temara"
        arrivee = "plage_harhoura"

    if choix_algo == 5:
        algo = AlgorithmeAStar(ville)
        nom_algo = "A* (A-Etoile)"
    elif choix_algo == 4:
        algo = AlgorithmeHillClimbing(ville)
        nom_algo = "Hill Climbing"
    elif choix_algo == 3:
        algo = AlgorithmeGreedy(ville)
        nom_algo = "Greedy Search"
    elif choix_algo == 2:
        algo = AlgorithmeNonDeterministe(ville)
        nom_algo = "Non-Déterministe"
    else:
        algo = AlgorithmeBFS(ville)
        nom_algo = "BFS"

    print(f"\nCalcul du trajet : [{ville.get_nom(depart)}  ----({nom_algo})---->  {ville.get_nom(arrivee)}]")
    
    resultat = algo.rechercher(depart, arrivee)

    if resultat:
        print(f"\n✅ Terminé ! Distance totale : {resultat['distance']} km")
        print(f"👉 Nœuds visités par l'algorithme : {resultat['stats']['noeuds_visites']}")
        
        # On génère la page Web
        generer_page_web(
            ville=ville, 
            depart=depart, 
            arrivee=arrivee, 
            historique=algo.historique_etapes, 
            chemin_final=resultat["chemin"],
            nom_algo=nom_algo
        )
        
        # Ouvre automatiquement la page dans le navigateur par défaut
        print("\n🌐 Ouverture automatique de la carte dans le navigateur...")
        chemin_complet = "file://" + os.path.realpath("carte_interactive_bfs.html")
        webbrowser.open(chemin_complet)
        
    else:
        print("Oops, l'algorithme n'a pas pu trouver de chemin.")

if __name__ == "__main__":
    main()
