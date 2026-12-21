import time
import requests
from pg8000.dbapi import Error as DatabaseError
import hashlib
import json

from app.prometheus_client import get_firing_alerts
from app.database import save_alert_incident


def sync_alerts():
    alerts = get_firing_alerts()
    saved = 0

    for alert in alerts:
        labels = alert["labels"]

        identity = json.dumps(
            {
                "labels": labels,
                "active_at": alert["activeAt"]
            },
            sort_keys=True
        )

        alert_key = hashlib.sha256(
            identity.encode()
        ).hexdigest()

        severity = labels.get("severity", "warning")

        anomaly = {
            "alert": labels["alertname"],
            "severity": severity,
            "value": alert.get("value"),
            "active_at": alert["activeAt"],
            "message": alert["annotations"].get(
                "summary", "Infrastructure alert"
            )
        }

        incident_id = save_alert_incident(
            alert_key,
            severity,
            anomaly
        )

        if incident_id is not None:
            saved += 1

    return saved


def run_worker(interval=30):
    print("Alert worker started")

    while True:
        try:
            saved = sync_alerts()
            print("New incidents saved:", saved)

        except (requests.RequestException,
                DatabaseError, RuntimeError) as error:
            print("Alert sync failed:", type(error).__name__)

        time.sleep(interval)


if __name__ == "__main__":
    try:
        run_worker()
    except KeyboardInterrupt:
        print("Alert worker stopped")