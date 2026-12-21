from prometheus_client import (
    Gauge,
    CollectorRegistry,
    generate_latest
)

from app.metrics import get_system_metrics


def collect_prometheus_metrics():

    registry = CollectorRegistry()

    cpu = Gauge(
        "system_cpu_percent",
        "System CPU usage percentage",
        registry=registry
    )

    memory = Gauge(
        "system_memory_percent",
        "System memory usage percentage",
        registry=registry
    )

    disk = Gauge(
        "system_disk_percent",
        "System disk usage percentage",
        registry=registry
    )

    metrics = get_system_metrics()

    cpu.set(metrics["cpu_percent"])
    memory.set(metrics["memory_percent"])
    disk.set(metrics["disk_percent"])

    return generate_latest(registry)