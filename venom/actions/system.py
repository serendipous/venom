import psutil


def disk_usage():

    disk = psutil.disk_usage("/")

    return {
        "total_gb": disk.total / 1e9,
        "used_gb": disk.used / 1e9,
        "free_gb": disk.free / 1e9,
        "percent": disk.percent,
    }