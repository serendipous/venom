from pathlib import Path


def find_large_files(path=".", limit=10, max_results=None):
    if max_results is not None:
        limit = max_results

    path = Path(path).expanduser()
    files = []

    for p in path.rglob("*"):
        if p.is_file():
            try:
                files.append((p.stat().st_size, str(p)))
            except Exception:
                pass

    files.sort(reverse=True)
    return files[:limit]