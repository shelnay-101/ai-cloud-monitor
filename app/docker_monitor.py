import docker


def get_containers():

    client = docker.from_env(timeout=5)

    try:
        containers = []

        for container in client.containers.list(all=True):

            containers.append({
                "id": container.short_id,
                "name": container.name,
                "image": container.attrs["Config"]["Image"],
                "status": container.status
            })

        return {
            "total_containers": len(containers),
            "containers": containers
        }

    finally:
        client.close()    
        
def get_container_stats():

    client = docker.from_env(timeout=10)

    try:
        results = []

        for container in client.containers.list():

            stats = container.stats(stream=False)

            cpu = stats["cpu_stats"]
            previous_cpu = stats["precpu_stats"]

            cpu_delta = (
                cpu["cpu_usage"]["total_usage"]
                - previous_cpu["cpu_usage"]["total_usage"]
            )

            system_delta = (
                cpu.get("system_cpu_usage", 0)
                - previous_cpu.get("system_cpu_usage", 0)
            )

            cpu_count = cpu.get("online_cpus") or len(
                cpu["cpu_usage"].get("percpu_usage") or []
            )

            cpu_percent = None

            if system_delta > 0 and cpu_delta >= 0 and cpu_count:
                cpu_percent = round(
                    (cpu_delta / system_delta)
                    * cpu_count * 100, 2
                )

            memory = stats["memory_stats"]
            memory_usage = memory.get("usage", 0)
            memory_limit = memory.get("limit", 0)

            memory_percent = None

            if memory_limit > 0:
                memory_percent = round(
                    memory_usage / memory_limit * 100, 2
                )

            health = container.attrs["State"].get(
                "Health", {}
            ).get("Status", "not configured")

            results.append({
                "name": container.name,
                "status": container.status,
                "health": health,
                "cpu_percent": cpu_percent,
                "memory_usage_mib": round(
                    memory_usage / 1024**2, 2
                ),
                "memory_limit_mib": round(
                    memory_limit / 1024**2, 2
                ),
                "memory_percent": memory_percent
            })

        return {
            "running_containers": len(results),
            "containers": results
        }

    finally:
        client.close()