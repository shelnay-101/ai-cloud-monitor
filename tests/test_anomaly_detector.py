from app import anomaly_detector


def test_normal_metrics(monkeypatch):

    monkeypatch.setattr(
        anomaly_detector,
        "get_system_metrics",
        lambda: {
            "cpu_percent": 20,
            "memory_percent": 40,
            "disk_percent": 30
        }
    )

    monkeypatch.setattr(
        anomaly_detector,
        "detect_container_anomalies",
        lambda: []
    )

    result = anomaly_detector.detect_anomalies()

    assert result["status"] == "normal"

    assert result["total_anomalies"] == 0


def test_high_memory(monkeypatch):

    monkeypatch.setattr(
        anomaly_detector,
        "get_system_metrics",
        lambda: {
            "cpu_percent": 20,
            "memory_percent": 85,
            "disk_percent": 30
        }
    )

    monkeypatch.setattr(
        anomaly_detector,
        "detect_container_anomalies",
        lambda: []
    )

    result = anomaly_detector.detect_anomalies()

    assert result["status"] == "warning"

    assert result["total_anomalies"] == 1


def test_critical_cpu(monkeypatch):

    monkeypatch.setattr(
        anomaly_detector,
        "get_system_metrics",
        lambda: {
            "cpu_percent": 95,
            "memory_percent": 40,
            "disk_percent": 30
        }
    )

    monkeypatch.setattr(
        anomaly_detector,
        "detect_container_anomalies",
        lambda: []
    )

    result = anomaly_detector.detect_anomalies()

    assert result["status"] == "critical"