"""
Serveur Web Flask - Fait le lien entre l'interface et le solveur OR-Tools.
"""
from flask import Flask, render_template, jsonify, request
from solver import JOUEURS_DB, FORMATIONS, resoudre_equipe

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/joueurs")
def get_joueurs():
    return jsonify([
        {"nom": j[0], "postes": j[1], "note": j[2], "valeur": j[3], "club": j[4], "age": j[5], "nat": j[6]}
        for j in JOUEURS_DB
    ])

@app.route("/formations")
def get_formations():
    """Renvoie les formations disponibles."""
    return jsonify(FORMATIONS)

@app.route("/solve", methods=["POST"])
def solve():
    data = request.json
    res = resoudre_equipe(data["formation"], int(data["budget"]), [], data["relation"])
    return jsonify(res)

if __name__ == "__main__":
    app.run(debug=True)
