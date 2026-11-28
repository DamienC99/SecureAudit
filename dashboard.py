from flask import Flask, request

app = Flask(__name__)

FORMULAIRE = """
<form method="post">
  <input name="target" placeholder="IP du serveur à auditer">
  <input name="user" placeholder="Utilisateur">
  <input type="password" name="password" placeholder="Mot de passe">
  <button type="submit">Demander l'audit</button>
</form>
"""

@app.route("/", methods=["GET", "POST"])
def accueil():
    if request.method == "POST":
        target = request.form["target"]
        user = request.form["user"]
        password = request.form["password"]
        return f"IP du serveur {target}, de {user}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
