import time
import requests
from flask import Flask, render_template, jsonify

app = Flask(__name__)

SERVICES = [
    {"name": "GitHub API", "url": "https://github.com"},
    {"name": "Cloudflare DNS", "url": "https://1.1.1"},
    {"name": "JSONPlaceholder API", "url": "https://typicode.com"},
    {"name": "HTTPBin Status", "url": "https://httpbin.org"},
]

def check_services():
    results = []
    for service in SERVICES:
        start = time.time()
        try:
            response = requests.get(service["url"], timeout=4)
            latency = round((time.time() - start) * 1000)
            status = "Online" if response.status_code < 400 else f"Error ({response.status_code})"
        except requests.RequestException:
            latency = None
            status = "Offline"

        results.append({
            "name": service["name"],
            "url": service["url"],
            "status": status,
            "latency_ms": latency
        })
    return results

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/status")
def api_status():
    return jsonify({"services": check_services()})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
