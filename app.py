
from flask import Flask, request, jsonify
from mlib import predict_height, convert_height

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to the Updated MLB Height Prediction Service - Version 2!"


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict) or "weight" not in data:
            return jsonify({"error": "Weight is required"}), 400

        weight = float(data["weight"])

        height = predict_height(weight)

        return jsonify({
            "weight": weight,
            "predicted_height_inches": height,
            "predicted_height": convert_height(height)
        })

    except (ValueError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

