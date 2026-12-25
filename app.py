import sqlite3
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
DB = "noms.db"

PAGE = """
<h1>Mes noms</h1>
<form method="post">
  <input name="nom" required>
  <button>Ajouter</button>
</form>
<ul>{% for n in noms %}<li>{{ n[0] }}</li>{% endfor %}</ul>
"""

def executer(sql, params=()):
    con = sqlite3.connect(DB)
    lignes = con.execute(sql, params).fetchall()
    con.commit()
    con.close()
    return lignes

executer("CREATE TABLE IF NOT EXISTS personnes (nom TEXT)")

@app.route("/", methods=["GET", "POST"])
def accueil():
    if request.method == "POST":
        executer("INSERT INTO personnes VALUES (?)", (request.form["nom"],))
        return redirect("/")
    return render_template_string(PAGE, noms=executer("SELECT nom FROM personnes"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)