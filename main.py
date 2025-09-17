from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/generate-details", methods=["POST"])
def generate_details():
    data = request.json

    # Convertir JJ-MM-AAAA -> AAAA-MM-JJ
    birth_date = data.get("birth_date")
    if birth_date and "-" in birth_date:
        jj, mm, aaaa = birth_date.split("-")
        birth_date = f"{aaaa}-{mm}-{jj}"

    params = {
        "name": data.get("name"),
        "profession": data.get("profession"),
        "birth_date": birth_date,
        "birth_time": data.get("birth_time"),
        "birth_location": data.get("birth_location"),
    }

    url = "https://astrology-hd-api.onrender.com/generate-details"
    resp = requests.get(url, params=params)
    return jsonify(resp.json())

@app.route("/brand-template", methods=["GET"])
def get_brand_template():
    url = "https://astrology-hd-api.onrender.com/brand-template"
    resp = requests.get(url)
    return jsonify(resp.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
