import psutil


def top_processes(limit=10):

    processes = []

    for p in psutil.process_iter(["pid", "name", "memory_info"]):
        try:
            mem = p.info["memory_info"].rss
            processes.append((mem, p.info["name"], p.info["pid"]))
        except Exception:
            pass

    processes.sort(reverse=True)

    return processes[:limit]