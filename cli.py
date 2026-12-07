
import argparse
import requests

parser = argparse.ArgumentParser(
    description="MLB Height Prediction CLI"
)

parser.add_argument("weight", type=float)

parser.add_argument(
    "--url",
    default="http://localhost:8080"
)

args = parser.parse_args()

response = requests.post(
    args.url.rstrip("/") + "/predict",
    json={"weight": args.weight},
    timeout=30
)

print(response.json())
