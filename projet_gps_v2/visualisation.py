"""
Projet GPS - Temara, Maroc (Version 2)
Fichier : visualisation.py

Ce fichier s'occupe UNIQUEMENT de générer l'animation Web du BFS.
"""

import json

def generer_page_web(ville, depart, arrivee, historique, chemin_final, nom_algo="BFS"):
    """
    Génère un fichier HTML interactif avec la carte de Temara 
    et l'animation pas-à-pas de l'algorithme.
    """
    
    # 1. On prépare les données pour le Javascript
    donnees_noeuds = []
    for id_noeud, (lat, lon) in ville.coordonnees.items():
        donnees_noeuds.append({
            "id": id_noeud,
            "nom": ville.get_nom(id_noeud),
            "lat": lat,
            "lon": lon
        })
        
    donnees_aretes = []
    # Pour ne pas dessiner la même route 2 fois (aller et retour)
    routes_vues = set()
    for id_a, voisins in ville.graphe.items():
        for id_b, _ in voisins:
            route = tuple(sorted([id_a, id_b]))
            if route not in routes_vues:
                routes_vues.add(route)
                donnees_aretes.append({"a": id_a, "b": id_b})

    # On convertit ça en texte JSON pour le HTML
    json_noeuds = json.dumps(donnees_noeuds)
    json_aretes = json.dumps(donnees_aretes)
    json_historique = json.dumps(historique)

    # 2. Le code de la page Web (HTML + CSS + Javascript)
    html_code = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Visualisation {nom_algo} - Temara</title>
    <!-- On charge Leaflet (La carte) -->
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 0; padding: 0; display: flex; height: 100vh; background-color: #1e1e1e; color: white; }}
        #carte {{ flex: 2; height: 100%; }}
        #panneau {{ flex: 1; padding: 20px; overflow-y: auto; background-color: #2d2d2d; border-left: 2px solid #555; }}
        button {{ padding: 15px; font-size: 18px; width: 100%; background-color: #3498db; color: white; border: none; cursor: pointer; border-radius: 5px; margin-bottom: 20px; }}
        button:hover {{ background-color: #2980b9; }}
        .box {{ background-color: #3d3d3d; padding: 15px; border-radius: 5px; margin-bottom: 15px; }}
        h2, h3 {{ margin-top: 0; }}
        .legende span {{ display: inline-block; width: 15px; height: 15px; border-radius: 50%; margin-right: 10px; }}
        .color-visite {{ background-color: #9b59b6; }}
        .color-file {{ background-color: #e67e22; }}
        .color-actuel {{ background-color: #f1c40f; box-shadow: 0 0 10px #f1c40f; }}
        .color-chemin {{ background-color: #2ecc71; }}
        #etat_file {{ font-family: monospace; color: #e67e22; }}
    </style>
</head>
<body>

    <div id="carte"></div>
    
    <div id="panneau">
        <h2>Algorithme : {nom_algo}</h2>
        <p><strong>Départ :</strong> {ville.get_nom(depart)}</p>
        <p><strong>Arrivée :</strong> {ville.get_nom(arrivee)}</p>
        
        <button id="btn-etape" onclick="etapeSuivante()">▶️ Démarrer l'animation (Étape par étape)</button>
        
        <div class="box">
            <h3>Statut Actuel (Itération <span id="txt-iteration">0</span>)</h3>
            <p><strong>Nœud regardé :</strong> <span id="txt-actuel">-</span></p>
            <p><strong>Distance explorée :</strong> <span id="txt-distance" style="color: #2ecc71;">0</span> km</p>
            <p><strong>Dans la file d'attente (FIFO) :</strong></p>
            <div id="etat_file">[]</div>
            <p><em>(Le premier de cette liste sera le prochain exploré)</em></p>
        </div>

        <div class="box legende">
            <h3>Légende</h3>
            <p><span class="color-actuel"></span> Nœud en cours d'exploration</p>
            <p><span class="color-file"></span> Dans la file d'attente</p>
            <p><span class="color-visite"></span> Déjà visité (On n'y retourne plus)</p>
            <p><span class="color-chemin"></span> Chemin final trouvé</p>
        </div>
    </div>

    <script>
        // Données Python injectées en Javascript
        const noeuds = {json_noeuds};
        const aretes = {json_aretes};
        const historique = {json_historique};
        
        // Initialisation de la Carte Leaflet centrée sur Temara
        const map = L.map('carte').setView([33.927, -6.916], 14);
        L.tileLayer('https://{{s}}.basemaps.cartocdn.com/dark_all/{{z}}/{{x}}/{{y}}{{r}}.png', {{
            attribution: '© OpenStreetMap contributors © CARTO'
        }}).addTo(map);

        // Dessiner les routes (en gris clair)
        const dictionnaireCoords = {{}};
        noeuds.forEach(n => {{ dictionnaireCoords[n.id] = [n.lat, n.lon]; }});
        
        aretes.forEach(route => {{
            L.polyline([dictionnaireCoords[route.a], dictionnaireCoords[route.b]], 
                {{ color: '#555', weight: 2, opacity: 0.5 }}).addTo(map);
        }});

        // Ajouter les marqueurs (cercles) pour chaque noeud
        const cercles = {{}};
        noeuds.forEach(n => {{
            cercles[n.id] = L.circleMarker([n.lat, n.lon], {{
                radius: 6, fillColor: '#888', color: '#000', weight: 1, fillOpacity: 0.8
            }}).bindTooltip(n.nom).addTo(map);
        }});

        // Fonction pour surligner le point de départ et d'arrivée
        cercles["{depart}"].setStyle({{radius: 10, fillColor: 'blue', color: 'white'}});
        cercles["{arrivee}"].setStyle({{radius: 10, fillColor: 'red', color: 'white'}});

        // --- Logique d'animation pas-à-pas ---
        let etapeActuelle = 0;

        function etapeSuivante() {{
            if (etapeActuelle >= historique.length) {{
                alert("L'algorithme a terminé !");
                return;
            }}

            const donneesEtape = historique[etapeActuelle];
            document.getElementById('btn-etape').innerText = "➡️ Étape Suivante";

            if (donneesEtape.action === "exploration") {{
                document.getElementById('txt-iteration').innerText = donneesEtape.iteration;
                
                // Trouver le nom du noeud exploré
                const nActuel = noeuds.find(n => n.id === donneesEtape.noeud);
                document.getElementById('txt-actuel').innerText = nActuel ? nActuel.nom : donneesEtape.noeud;
                document.getElementById('txt-distance').innerText = donneesEtape.distance_parcourue;
                
                // Mettre à jour l'affichage de la file
                const nomsFile = donneesEtape.file_attente.map(id => {{
                    const m = noeuds.find(n => n.id === id); return m ? m.nom : id;
                }});
                document.getElementById('etat_file').innerText = "[ " + nomsFile.join(" , ") + " ]";

                // Mise à jour des couleurs sur la carte
                // 1. Remettre ceux qui étaient en attente à gris (s'ils n'y sont plus)
                // 2. Colorer les visités en violet
                donneesEtape.visites.forEach(id => {{
                    if(id !== "{depart}" && id !== "{arrivee}") cercles[id].setStyle({{fillColor: '#9b59b6'}});
                }});
                
                // 3. Colorer la file d'attente en orange
                donneesEtape.file_attente.forEach(id => {{
                    if(id !== "{depart}" && id !== "{arrivee}") cercles[id].setStyle({{fillColor: '#e67e22'}});
                }});
                
                // 4. Colorer le noeud actuel en jaune clignotant
                if(donneesEtape.noeud !== "{depart}" && donneesEtape.noeud !== "{arrivee}") {{
                    cercles[donneesEtape.noeud].setStyle({{fillColor: '#f1c40f', radius: 9}});
                    // Remettre sa taille normale dans 500ms
                    setTimeout(() => cercles[donneesEtape.noeud].setStyle({{radius: 6}}), 500);
                }}

            }} else if (donneesEtape.action === "succes") {{
                document.getElementById('btn-etape').innerText = "✅ Terminé!";
                document.getElementById('txt-actuel').innerText = "ARRIVÉE ATTEINTE";
                document.getElementById('txt-distance').innerText = donneesEtape.distance_finale;
                
                // Dessiner le chemin final en VERT
                const chemin = donneesEtape.chemin_final;
                const cheminCoords = chemin.map(id => dictionnaireCoords[id]);
                
                L.polyline(cheminCoords, {{color: '#2ecc71', weight: 6, opacity: 0.8}}).addTo(map);
                
                // Colorer les ronds du chemin
                chemin.forEach(id => {{
                    cercles[id].setStyle({{fillColor: '#2ecc71'}});
                }});
                // Garder depart bleu et arrivée rouge
                cercles["{depart}"].setStyle({{fillColor: 'blue'}});
                cercles["{arrivee}"].setStyle({{fillColor: 'red'}});
            }}

            etapeActuelle++;
        }}
    </script>
</body>
</html>
"""

    with open("carte_interactive_bfs.html", "w", encoding="utf-8") as f:
        f.write(html_code)
    
    print("✅ Fichier d'animation généré : 'carte_interactive_bfs.html'")
