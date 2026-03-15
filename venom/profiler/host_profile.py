import getpass
import os
import platform
import shutil

import psutil

from venom.core.models import HostProfile

TOOLS = ["find", "du", "ps", "df", "curl", "grep"]


def build_host_profile() -> HostProfile:
    vm = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    available_tools = [tool for tool in TOOLS if shutil.which(tool)]

    return HostProfile(
        os_name=platform.system(),
        distro=platform.platform(),
        kernel=platform.release(),
        cpu_cores=os.cpu_count() or 1,
        ram_mb=vm.total // (1024 * 1024),
        disk_total_mb=disk.total // (1024 * 1024),
        disk_free_mb=disk.free // (1024 * 1024),
        current_user=getpass.getuser(),
        available_tools=available_tools,
    )