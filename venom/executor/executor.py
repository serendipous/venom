from venom.core.models import ActionPlan
from venom.actions import filesystem, processes, system

ACTION_MAP = {
    "find_large_files": filesystem.find_large_files,
    "top_processes": processes.top_processes,
    "disk_usage": system.disk_usage,
}


def execute_plan(plan: ActionPlan):
    result = None

    for step in plan.steps:
        if step.action == "print_result":
            return {"success": True, "output": result}

        if step.action == "unsupported_task":
            return {"success": False, "error": "Task not supported"}

        if step.action == "missing_capabilities":
            return {
                "success": False,
                "error": f"Missing capabilities: {step.args.get('missing', [])}",
            }

        func = ACTION_MAP.get(step.action)
        if not func:
            return {"success": False, "error": f"Unknown action {step.action}"}

        try:
            result = func(**step.args)
        except Exception as e:
            return {
                "success": False,
                "error": f"Action {step.action} failed: {str(e)}",
                "args": step.args,
            }

    return {"success": True, "output": result}