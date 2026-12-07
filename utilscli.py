
import subprocess
import requests
import sys


def retrain_model():
    subprocess.run(
        [sys.executable, "train_model.py"],
        check=True
    )


def check_health(url="http://localhost:8080"):
    response = requests.get(
        url.rstrip("/") + "/health",
        timeout=30
    )
    return response.json()


def batch_predict(weights, url="http://localhost:8080"):

    results = []

    for weight in weights:
        response = requests.post(
            url.rstrip("/") + "/predict",
            json={"weight": weight},
            timeout=30
        )

        results.append(response.json())

    return results
