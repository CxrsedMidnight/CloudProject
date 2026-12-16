from flask import Flask, request, Response
from model import verwijder_achtergrond

app = Flask(__name__)

@app.post("/verwerk")
def verwerk():
    bestand = request.files["file"]
    afbeelding_bytes = bestand.read()
    resultaat_bytes = verwijder_achtergrond(afbeelding_bytes)
    if resultaat_bytes is None:
        return "Geen object gevonden", 422
    return Response(resultaat_bytes, mimetype="image/png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)