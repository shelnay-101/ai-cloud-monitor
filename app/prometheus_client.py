import requests

PROMETHEUS_URL = "http://127.0.0.1:9090"


def get_firing_alerts():
    response = requests.get(
        f"{PROMETHEUS_URL}/api/v1/alerts",
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    alerts = data["data"]["alerts"]

    return [
        alert for alert in alerts
        if alert["state"] == "firing"
    ]