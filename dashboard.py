from flask import Flask, render_template, request
import json

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/config", methods=["GET", "POST"])
def config():

    if request.method == "POST":

        canal = request.form.get("canal")

        dados = {
            "canal_matchmaking": canal
        }

        with open("config.json", "w") as arquivo:
            json.dump(dados, arquivo, indent=4)

        print("Configuração salva!")

    return render_template("config.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)