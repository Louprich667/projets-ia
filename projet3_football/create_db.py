import json
import os

# Création d'une base de données riche de 48 joueurs (simulant le retour d'une API)
joueurs = [
    {"nom": "Lloris", "postes": ["G"], "note": 85, "valeur": 10, "club": "Tottenham", "age": 36, "nat": "FR"},
    {"nom": "Maignan", "postes": ["G"], "note": 87, "valeur": 45, "club": "Milan AC", "age": 28, "nat": "FR"},
    {"nom": "Courtois", "postes": ["G"], "note": 90, "valeur": 60, "club": "Real Madrid", "age": 31, "nat": "BE"},
    {"nom": "Donnarumma", "postes": ["G"], "note": 87, "valeur": 50, "club": "PSG", "age": 24, "nat": "IT"},
    
    {"nom": "Varane", "postes": ["DC"], "note": 85, "valeur": 35, "club": "Man United", "age": 30, "nat": "FR"},
    {"nom": "Marquinhos", "postes": ["DC", "MDC"], "note": 88, "valeur": 65, "club": "PSG", "age": 29, "nat": "BR"},
    {"nom": "Van Dijk", "postes": ["DC"], "note": 89, "valeur": 75, "club": "Liverpool", "age": 32, "nat": "NL"},
    {"nom": "Saliba", "postes": ["DC"], "note": 86, "valeur": 70, "club": "Arsenal", "age": 22, "nat": "FR"},
    {"nom": "Upamecano", "postes": ["DC"], "note": 84, "valeur": 45, "club": "Bayern", "age": 25, "nat": "FR"},
    {"nom": "Ramos", "postes": ["DC", "DD"], "note": 84, "valeur": 10, "club": "Seville", "age": 37, "nat": "ES"},
    {"nom": "Bastoni", "postes": ["DC"], "note": 85, "valeur": 50, "club": "Inter Milan", "age": 24, "nat": "IT"},
    {"nom": "Gvardiol", "postes": ["DC", "DG"], "note": 86, "valeur": 80, "club": "Man City", "age": 21, "nat": "HR"},
    
    {"nom": "Hakimi", "postes": ["DD"], "note": 84, "valeur": 65, "club": "PSG", "age": 25, "nat": "MA"},
    {"nom": "Walker", "postes": ["DD", "DC"], "note": 85, "valeur": 30, "club": "Man City", "age": 33, "nat": "EN"},
    {"nom": "Arnold", "postes": ["DD", "MC"], "note": 86, "valeur": 60, "club": "Liverpool", "age": 25, "nat": "EN"},
    {"nom": "James", "postes": ["DD"], "note": 84, "valeur": 45, "club": "Chelsea", "age": 24, "nat": "EN"},
    
    {"nom": "Hernandez", "postes": ["DG", "DC"], "note": 84, "valeur": 50, "club": "Milan AC", "age": 26, "nat": "FR"},
    {"nom": "Davies", "postes": ["DG", "AG"], "note": 85, "valeur": 60, "club": "Bayern", "age": 23, "nat": "CA"},
    {"nom": "Robertson", "postes": ["DG"], "note": 86, "valeur": 45, "club": "Liverpool", "age": 29, "nat": "SC"},
    {"nom": "Nuno Mendes", "postes": ["DG"], "note": 83, "valeur": 50, "club": "PSG", "age": 21, "nat": "PT"},
    
    {"nom": "Kante", "postes": ["MDC", "MC"], "note": 87, "valeur": 20, "club": "Al-Ittihad", "age": 32, "nat": "FR"},
    {"nom": "Casemiro", "postes": ["MDC", "DC"], "note": 89, "valeur": 40, "club": "Man United", "age": 31, "nat": "BR"},
    {"nom": "Rodri", "postes": ["MDC"], "note": 89, "valeur": 90, "club": "Man City", "age": 27, "nat": "ES"},
    {"nom": "Tchouameni", "postes": ["MDC", "MC"], "note": 84, "valeur": 65, "club": "Real Madrid", "age": 23, "nat": "FR"},
    {"nom": "Camavinga", "postes": ["MDC", "MC", "DG"], "note": 83, "valeur": 60, "club": "Real Madrid", "age": 21, "nat": "FR"},
    
    {"nom": "Zidane", "postes": ["MOC", "MC"], "note": 96, "valeur": 200, "club": "Icons", "age": 45, "nat": "FR"},
    {"nom": "De Bruyne", "postes": ["MOC", "MC"], "note": 91, "valeur": 110, "club": "Man City", "age": 32, "nat": "BE"},
    {"nom": "Bellingham", "postes": ["MC", "MOC"], "note": 89, "valeur": 130, "club": "Real Madrid", "age": 20, "nat": "EN"},
    {"nom": "Pedri", "postes": ["MC", "MOC"], "note": 86, "valeur": 90, "club": "Barcelone", "age": 21, "nat": "ES"},
    {"nom": "Pogba", "postes": ["MC"], "note": 84, "valeur": 15, "club": "Juventus", "age": 30, "nat": "FR"},
    {"nom": "Valverde", "postes": ["MC", "AD"], "note": 88, "valeur": 100, "club": "Real Madrid", "age": 25, "nat": "UY"},
    {"nom": "Zaire-Emery", "postes": ["MC", "MDC"], "note": 80, "valeur": 40, "club": "PSG", "age": 18, "nat": "FR"},
    {"nom": "Gavi", "postes": ["MC", "AG"], "note": 83, "valeur": 60, "club": "Barcelone", "age": 19, "nat": "ES"},
    {"nom": "Odegaard", "postes": ["MOC", "MC"], "note": 87, "valeur": 85, "club": "Arsenal", "age": 25, "nat": "NO"},
    
    {"nom": "Mbappe", "postes": ["BU", "AG"], "note": 92, "valeur": 180, "club": "PSG", "age": 24, "nat": "FR"},
    {"nom": "Vinicius", "postes": ["AG", "BU"], "note": 89, "valeur": 150, "club": "Real Madrid", "age": 23, "nat": "BR"},
    {"nom": "Leao", "postes": ["AG", "BU"], "note": 86, "valeur": 90, "club": "Milan AC", "age": 24, "nat": "PT"},
    {"nom": "Kvaratskhelia", "postes": ["AG"], "note": 86, "valeur": 85, "club": "Naples", "age": 22, "nat": "GE"},
    
    {"nom": "Messi", "postes": ["AD", "MOC", "BU"], "note": 91, "valeur": 50, "club": "Inter Miami", "age": 36, "nat": "AR"},
    {"nom": "Salah", "postes": ["AD"], "note": 89, "valeur": 80, "club": "Liverpool", "age": 31, "nat": "EG"},
    {"nom": "Saka", "postes": ["AD", "MD"], "note": 86, "valeur": 100, "club": "Arsenal", "age": 22, "nat": "EN"},
    {"nom": "Dembele", "postes": ["AD", "AG"], "note": 85, "valeur": 60, "club": "PSG", "age": 26, "nat": "FR"},
    
    {"nom": "Haaland", "postes": ["BU"], "note": 91, "valeur": 170, "club": "Man City", "age": 23, "nat": "NO"},
    {"nom": "Benzema", "postes": ["BU"], "note": 89, "valeur": 30, "club": "Al-Ittihad", "age": 35, "nat": "FR"},
    {"nom": "Giroud", "postes": ["BU"], "note": 83, "valeur": 5, "club": "Milan AC", "age": 37, "nat": "FR"},
    {"nom": "Griezmann", "postes": ["BU", "MOC", "MC"], "note": 88, "valeur": 50, "club": "Atletico", "age": 32, "nat": "FR"},
    {"nom": "Osimhen", "postes": ["BU"], "note": 88, "valeur": 120, "club": "Naples", "age": 25, "nat": "NG"},
    {"nom": "Endrick", "postes": ["BU"], "note": 78, "valeur": 30, "club": "Palmeiras", "age": 17, "nat": "BR"},
]

filepath = os.path.join(os.path.dirname(__file__), 'joueurs.json')
with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(joueurs, f, indent=4, ensure_ascii=False)

print(f"{len(joueurs)} joueurs générés dans joueurs.json")
