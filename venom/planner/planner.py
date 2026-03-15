from venom.core.models import ActionPlan, HostProfile, IntentSpec, PlanStep


def build_plan(intent: IntentSpec, profile: HostProfile) -> ActionPlan:
    args = {**intent.target, **intent.constraints}

    if "max_results" in args and "limit" not in args:
        args["limit"] = args.pop("max_results")

    if intent.goal == "find_large_files":
        args.setdefault("path", "~/Downloads")
        args.setdefault("limit", 10)
        return ActionPlan(
            steps=[
                PlanStep(action="find_large_files", args=args),
                PlanStep(action="print_result"),
            ]
        )

    if intent.goal == "top_processes":
        args.setdefault("limit", 10)
        return ActionPlan(
            steps=[
                PlanStep(action="top_processes", args=args),
                PlanStep(action="print_result"),
            ]
        )

    if intent.goal == "disk_usage":
        return ActionPlan(
            steps=[
                PlanStep(action="disk_usage", args=args),
                PlanStep(action="print_result"),
            ]
        )

    return ActionPlan(
        steps=[PlanStep(action="unsupported_task", args={"goal": intent.goal})]
    )