from flask import Flask, render_template, request
from datetime import datetime
app = Flask(__name__)


@app.get("/")
def home():
    prenom = "Alex"
    cours = ["Flask", "Jinja", "HTTP"]
    aujourdhui = datetime.now()
    return render_template("hello.html",
                           prenom=prenom,
                           cours=cours,
                           aujourdhui=aujourdhui)
@app.get("/bonjour/<nom>")
def bonjour(nom):
    return render_template("hello.html",
                           prenom=nom,
                           cours=["Flask"],
                           aujourdhui=None)

@app.get("/formulaire")
def formulaire():
    return render_template("formulaire.html")

@app.post("/formulaire")
def champs():
    nom = request.form.get("nom")
    age = request.form.get("age")

    if not nom or not age:
        message = "remplir tous les champs."
        return render_template("formulaire.html", message=message)

    return render_template("hello.html", prenom=nom, age=age)

if __name__ == "__main__":
    app.run(debug=True)
