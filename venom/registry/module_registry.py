from venom.core.module_spec import ModuleSpec

MODULES = [
    ModuleSpec(
        name="find_large_files",
        kind="action",
        requires_capabilities=["filesystem_read"],
        produces=["file_list"],
        risk="low",
        entrypoint="venom.actions.filesystem.find_large_files",
        description="Finds the largest files under a path",
    ),
    ModuleSpec(
        name="top_processes",
        kind="action",
        requires_capabilities=["process_inspection"],
        produces=["process_list"],
        risk="low",
        entrypoint="venom.actions.processes.top_processes",
        description="Lists top processes by memory",
    ),
    ModuleSpec(
        name="disk_usage",
        kind="action",
        requires_capabilities=["disk_inspection"],
        produces=["disk_stats"],
        risk="low",
        entrypoint="venom.actions.system.disk_usage",
        description="Shows disk usage statistics",
    ),
]