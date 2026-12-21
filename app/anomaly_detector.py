from app.docker_monitor import get_containers
from app.metrics import get_system_metrics

THRESHOLDS = {
    "cpu_percent": {"warning": 70, "critical": 90},
    "memory_percent": {"warning": 70, "critical": 90},
    "disk_percent": {"warning": 70, "critical": 90}
}

EXPECTED_CONTAINERS = [
    "ai-document-assistant-app-1",
    "ai-document-assistant-db-1",
    "ai-document-assistant-object-storage-1"
]

def detect_anomalies():

    metrics = get_system_metrics()
    anomalies = []

    for metric, limits in THRESHOLDS.items():

        value = metrics[metric]

        if value >= limits["critical"]:
            severity = "critical"

        elif value >= limits["warning"]:
            severity = "warning"

        else:
            continue

        anomalies.append({
            "metric": metric,
            "value": value,
            "severity": severity,
            "message": f"{metric} is at {value}%"
        })

    anomalies.extend(detect_container_anomalies())

    if any(a["severity"] == "critical" for a in anomalies):
        status = "critical"

    elif anomalies:
        status = "warning"

    else:
        status = "normal"

    return {
        "status": status,
        "total_anomalies": len(anomalies),
        "anomalies": anomalies
    }
    
def detect_container_anomalies():

    data = get_containers()

    containers = {
        container["name"]: container
        for container in data["containers"]
    }

    anomalies = []

    for name in EXPECTED_CONTAINERS:

        container = containers.get(name)

        if container is None:
            status = "missing"
        else:
            status = container["status"]

        if status != "running":

            anomalies.append({
                "container": name,
                "status": status,
                "severity": "critical",
                "message": f"{name} is {status}"
            })

    return anomalies