from venom.core.models import IntentSpec
from venom.parser.rules import parse_task as parse_task_rules
from venom.parser.groq_parser import parse_task_with_groq


def parse_task(task: str) -> IntentSpec:
    try:
        data = parse_task_with_groq(task)
        return IntentSpec(**data)
    except Exception:
        return parse_task_rules(task)