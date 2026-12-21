import time
import psutil


def get_system_metrics():

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")

    return {
        "cpu_percent": cpu,
        "memory_percent": memory.percent,
        "memory_total_gb": round(memory.total / 1024**3, 2),
        "memory_used_gb": round(memory.used / 1024**3, 2),
        "disk_percent": disk.percent,
        "disk_total_gb": round(disk.total / 1024**3, 2),
        "disk_used_gb": round(disk.used / 1024**3, 2)
    }
    
def get_network_metrics():

    network = psutil.net_io_counters()

    return {
        "bytes_sent": network.bytes_sent,
        "bytes_received": network.bytes_recv,
        "packets_sent": network.packets_sent,
        "packets_received": network.packets_recv
    }
    
def get_uptime():

    uptime = time.time() - psutil.boot_time()

    return {
        "uptime_seconds": int(uptime),
        "uptime_hours": round(uptime / 3600, 2)
    }
    
def get_process_metrics():

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):
        try:
            processes.append(process.info)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(
        key=lambda p: p["memory_percent"] or 0,
        reverse=True
    )

    return {
        "total_processes": len(processes),
        "top_processes": processes[:5]
    }