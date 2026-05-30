"contient tout ce qui a avoir avec les données de la carte "
"importation du module math pour utiliser tout ce qui est trigo"
"permet le calcule de la formule de haversine, pour calculer la distance réel entre deux points"




import math #Comme dit en haut 

class GrapheTemara: #creation de l'objet qui va representer la ville de temara
    """
    Représentation du réseau routier de Temara.
    Contient 43 lieux réels (Nœuds) et 71 routes (Arêtes).
    """
    def __init__(self):#constructeur qui s'execute des que j'instancie l'objet autre part 
        # Coordonnées GPS réelles des 43 lieux de Temara
        self.coordonnees = {#dictonnaire key value tu connais , avec self qui permet de montrer des attribus specifique a cette objet 
            # --- Centre-ville ---
            "gare_temara": (33.9268, -6.9065),
            "mosquee_sounna": (33.9285, -6.9080),
            "place_centrale": (33.9292, -6.9110),
            "avenue_hassan2": (33.9275, -6.9135),
            "marche_central": (33.9300, -6.9095),
            "poste_temara": (33.9310, -6.9120),
            
            # --- Massira ---
            "souk_massira": (33.9220, -6.9180),
            "massira1_entree": (33.9245, -6.9155),
            "massira2_centre": (33.9210, -6.9200),
            "massira3_rond_point": (33.9190, -6.9230),
            "lycee_massira": (33.9200, -6.9160),
            "pharmacie_massira": (33.9230, -6.9170),
            
            # --- Harhoura ---
            "entree_harhoura": (33.9380, -6.9360),
            "plage_harhoura": (33.9415, -6.9360),
            "centre_harhoura": (33.9400, -6.9390),
            "grotte_harhoura": (33.9440, -6.9320),
            "cafe_harhoura": (33.9428, -6.9340),
            
            # --- Guich Loudaya ---
            "guich_entree": (33.9350, -6.9050),
            "guich_mosquee": (33.9370, -6.9030),
            "guich_ecole": (33.9365, -6.9070),
            
            # --- Hay Salam / Wifak ---
            "hay_salam_entree": (33.9180, -6.9080),
            "hay_salam_mosquee": (33.9165, -6.9100),
            "wifak_centre": (33.9150, -6.9130),
            "wifak_parc": (33.9140, -6.9110),
            
            # --- El Menzeh ---
            "menzeh_entree": (33.9320, -6.9200),
            "menzeh_mosquee": (33.9335, -6.9220),
            "menzeh_ecole": (33.9340, -6.9190),
            
            # --- Ain Atiq ---
            "ain_atiq_entree": (33.9100, -6.9250),
            "ain_atiq_centre": (33.9080, -6.9280),
            "ain_atiq_marche": (33.9090, -6.9300),
            
            # --- Axes et autres ---
            "hopital_temara": (33.9260, -6.9020),
            "stade_municipal": (33.9240, -6.9040),
            "plage_temara": (33.9360, -6.9280),
            "foret_temara": (33.9130, -6.9320),
            "rond_point_centre": (33.9290, -6.9150),
            "boulevard_moulay_ali": (33.9255, -6.9170),
            "route_nationale": (33.9230, -6.9050),
            "pont_oued": (33.9315, -6.9170),
            "carrefour_harhoura": (33.9340, -6.9250),
            "zone_industrielle": (33.9170, -6.9000),
            "cimetiere_temara": (33.9200, -6.9080),
            "jardin_public": (33.9280, -6.9100),
            "complexe_sportif": (33.9220, -6.9100)
        }

        # Noms lisibles en français pour l'affichage
        self.noms_lieux = {#pour que cela soit plus propre dans le terminal et la carte 
            "gare_temara": "Gare de Témara",
            "mosquee_sounna": "Mosquée As-Sounna",
            "place_centrale": "Place Centrale Témara",
            "avenue_hassan2": "Avenue Hassan II",
            "marche_central": "Marché Central",
            "poste_temara": "Poste de Témara",
            "souk_massira": "Souk Massira II",
            "massira1_entree": "Entrée Massira I",
            "massira2_centre": "Centre Massira II",
            "massira3_rond_point": "Rond-point Massira III",
            "lycee_massira": "Lycée Massira",
            "pharmacie_massira": "Pharmacie Massira",
            "entree_harhoura": "Entrée Harhoura",
            "plage_harhoura": "Plage de Harhoura",
            "centre_harhoura": "Centre Harhoura",
            "grotte_harhoura": "Grotte des Contrebandiers",
            "cafe_harhoura": "Café Plage Harhoura",
            "guich_entree": "Entrée Guich Loudaya",
            "guich_mosquee": "Mosquée Guich Loudaya",
            "guich_ecole": "École Guich Loudaya",
            "hay_salam_entree": "Entrée Hay Salam",
            "hay_salam_mosquee": "Mosquée Hay Salam",
            "wifak_centre": "Centre Wifak",
            "wifak_parc": "Parc Wifak",
            "menzeh_entree": "Entrée El Menzeh",
            "menzeh_mosquee": "Mosquée El Menzeh",
            "menzeh_ecole": "École El Menzeh",
            "ain_atiq_entree": "Entrée Ain Atiq",
            "ain_atiq_centre": "Centre Ain Atiq",
            "ain_atiq_marche": "Marché Ain Atiq",
            "hopital_temara": "Hôpital de Témara",
            "stade_municipal": "Stade Municipal",
            "plage_temara": "Plage de Témara",
            "foret_temara": "Forêt de Témara",
            "rond_point_centre": "Rond-point Central",
            "boulevard_moulay_ali": "Boulevard Moulay",
            "route_nationale": "Route Nationale (N1)",
            "pont_oued": "Pont de l'Oued",
            "carrefour_harhoura": "Carrefour Harhoura",
            "zone_industrielle": "Zone Industrielle",
            "cimetiere_temara": "Cimetière",
            "jardin_public": "Jardin Public",
            "complexe_sportif": "Complexe Sportif"
        }

        # Les 71 arêtes (routes). Format (noeud1, noeud2)
        les_routes = [
            ("gare_temara", "mosquee_sounna"), ("gare_temara", "hopital_temara"), 
            ("gare_temara", "route_nationale"), ("mosquee_sounna", "place_centrale"), 
            ("mosquee_sounna", "jardin_public"), ("place_centrale", "marche_central"),
            ("place_centrale", "avenue_hassan2"), ("place_centrale", "rond_point_centre"),
            ("marche_central", "poste_temara"), ("marche_central", "jardin_public"),
            ("poste_temara", "pont_oued"), ("poste_temara", "menzeh_entree"),
            ("avenue_hassan2", "rond_point_centre"), ("avenue_hassan2", "boulevard_moulay_ali"),
            ("jardin_public", "rond_point_centre"), ("rond_point_centre", "massira1_entree"),
            ("rond_point_centre", "pont_oued"), ("boulevard_moulay_ali", "massira1_entree"),
            ("boulevard_moulay_ali", "pharmacie_massira"), ("boulevard_moulay_ali", "souk_massira"),
            ("massira1_entree", "pharmacie_massira"), ("massira1_entree", "souk_massira"),
            ("pharmacie_massira", "souk_massira"), ("pharmacie_massira", "lycee_massira"),
            ("souk_massira", "massira2_centre"), ("massira2_centre", "massira3_rond_point"),
            ("massira2_centre", "lycee_massira"), ("lycee_massira", "complexe_sportif"),
            ("lycee_massira", "cimetiere_temara"), ("massira3_rond_point", "ain_atiq_entree"),
            ("massira3_rond_point", "foret_temara"), ("ain_atiq_entree", "ain_atiq_centre"),
            ("ain_atiq_entree", "wifak_centre"), ("ain_atiq_centre", "ain_atiq_marche"),
            ("ain_atiq_centre", "foret_temara"), ("ain_atiq_marche", "foret_temara"),
            ("hay_salam_entree", "hay_salam_mosquee"), ("hay_salam_entree", "complexe_sportif"),
            ("hay_salam_entree", "cimetiere_temara"), ("hay_salam_entree", "route_nationale"),
            ("hay_salam_mosquee", "wifak_centre"), ("hay_salam_mosquee", "wifak_parc"),
            ("wifak_centre", "wifak_parc"), ("wifak_centre", "ain_atiq_entree"),
            ("wifak_parc", "zone_industrielle"), ("hopital_temara", "stade_municipal"),
            ("hopital_temara", "route_nationale"), ("stade_municipal", "route_nationale"),
            ("stade_municipal", "complexe_sportif"), ("route_nationale", "zone_industrielle"),
            ("zone_industrielle", "cimetiere_temara"), ("pont_oued", "menzeh_entree"),
            ("pont_oued", "carrefour_harhoura"), ("menzeh_entree", "menzeh_mosquee"),
            ("menzeh_entree", "menzeh_ecole"), ("menzeh_mosquee", "carrefour_harhoura"),
            ("menzeh_ecole", "guich_entree"), ("menzeh_ecole", "poste_temara"),
            ("guich_entree", "guich_mosquee"), ("guich_entree", "guich_ecole"),
            ("guich_entree", "menzeh_ecole"), ("guich_mosquee", "guich_ecole"),
            ("carrefour_harhoura", "plage_temara"), ("carrefour_harhoura", "entree_harhoura"),
            ("plage_temara", "entree_harhoura"), ("entree_harhoura", "centre_harhoura"),
            ("centre_harhoura", "plage_harhoura"), ("centre_harhoura", "cafe_harhoura"),
            ("plage_harhoura", "grotte_harhoura"), ("plage_harhoura", "cafe_harhoura"),
            ("cafe_harhoura", "grotte_harhoura")
        ]

        # On construit la vraie liste d'adjacence avec les distances
        self.graphe = {} #dictionnaire vide             
        for noeud in self.coordonnees:#pour chaque noeud dans self.coordonés 
            self.graphe[noeud] = []#cree une liste vide pour chaque noeud (avec une value vide , les noeuds sont les keys )
            
        for lieu_a, lieu_b in les_routes:
            distance = self.calculer_distance(lieu_a, lieu_b)#je fais apelle a la methode et en paramètre les noms des lieux 
            # Puisque c'est une route à double sens, on ajoute dans les deux:
            self.graphe[lieu_a].append((lieu_b, distance))#append le lieu a cote et la distance 
            self.graphe[lieu_b].append((lieu_a, distance))#deux sens dans un route 

    def get_voisins(self, noeud):#en paramètre le noeud 
        """Retourne la liste des (voisin, distance) depuis un noeud"""
        return self.graphe.get(noeud, [])#on trouve grace a la key qui est le parametre ici et return la value qui contient directement le noeud a cote et la distance qui le separe 

    def get_nom(self, id_noeud):
        """Retourne le nom lisible (ex: 'gare_temara' -> 'Gare de Témara')"""
        return self.noms_lieux.get(id_noeud, id_noeud)#cherche le cle ( le nom technique et return la valeur lisible)

    def calculer_distance(self, noeud1, noeud2):#calculer la  distance réel entre deux lieux 
        
        lat1, lon1 = self.coordonnees[noeud1] #on va chercher les latitudes et les longitudes du 1er noeuds
        lat2, lon2 = self.coordonnees[noeud2]# pareil 
        
        R = 6371.0 # Rayon de la Terre en km
        
        # Passage de degrés à radians (vu que l on va utiliser des fonctions trigo)
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        
        # Formule mathématique de Haversine
        " a  represnete la corde entre deux points "
        a = (math.sin(delta_lat / 2) ** 2 +
             math.cos(lat1_rad) * math.cos(lat2_rad) *
             math.sin(delta_lon / 2) ** 2)
        "c  represente la distance angulaire"
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        distance = R * c
        
        return round(distance, 3) #j arondi a 3 chiffre apres la virgule 

# Test rapide quand on execute graphe.py
if __name__ == "__main__":
    ville = GrapheTemara()
    print(" Le graphe a été généré avec succès!")
    print(f"Nombre de lieux : {len(ville.coordonnees)}")
    print(f"Les voisins de la Gare sont :")
    for voisin, dist in ville.get_voisins("gare_temara"):
        print(f"  -> {ville.get_nom(voisin)} ({dist} km)")
