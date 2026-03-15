from venom.core.models import IntentSpec


def parse_task(task: str) -> IntentSpec:
    text = task.lower().strip()

    if "largest files" in text or "biggest files" in text:
        return IntentSpec(
            goal="find_large_files",
            target={"path": "~/Downloads", "limit": 20},
            required_outputs=["file_list"],
            risk_level="low",
        )

    if "top processes" in text or "most memory" in text:
        return IntentSpec(
            goal="top_processes",
            target={"sort_by": "memory", "limit": 10},
            required_outputs=["process_list"],
            risk_level="low",
        )

    if "disk usage" in text:
        return IntentSpec(
            goal="disk_usage",
            target={"path": "/"},
            required_outputs=["disk_stats"],
            risk_level="low",
        )

    return IntentSpec(
        goal="summarize_directory",
        target={"raw_task": task},
        required_outputs=["summary"],
        risk_level="low",
    )