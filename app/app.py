import base64
import requests
from flask import Flask, request, Response

app = Flask(__name__)

PAGINA = """
<!doctype html>
<h2>Achtergrond verwijderen</h2>
<form action="/upload" method="post" enctype="multipart/form-data">
  <input type="file" name="file" accept="image/*" required>
  <button type="submit">Verwerk</button>
</form>
"""

@app.get("/")
def home():
    return PAGINA

@app.post("/upload")
def upload():
    bestand = request.files["file"]
    antwoord = requests.post(
        "http://model:8000/verwerk",
        files={"file": bestand.read()}
    )
    b64 = base64.b64encode(antwoord.content).decode()
    return PAGINA + f"""
    <div style="background: #ccc; display: inline-block;">
    <img src="data:image/png;base64,{b64}" style="max-width: 600px;">
    </div>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)