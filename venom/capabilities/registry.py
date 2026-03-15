from venom.core.models import HostProfile


def derive_capabilities(profile: HostProfile) -> list[str]:
    caps = ["system_info"]

    if "find" in profile.available_tools or "du" in profile.available_tools:
        caps.append("filesystem_read")

    if "ps" in profile.available_tools:
        caps.append("process_inspection")

    if "df" in profile.available_tools:
        caps.append("disk_inspection")

    if "curl" in profile.available_tools:
        caps.append("network_access")

    return caps