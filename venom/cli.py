import json
import typer

from venom.profiler.host_profile import build_host_profile
from venom.capabilities.registry import derive_capabilities
from venom.parser import parse_task
from venom.parser.groq_parser import parse_task_with_groq
from venom.planner.planner import build_plan
from venom.executor.executor import execute_plan
from venom.core.models import IntentSpec

app = typer.Typer()


@app.command()
def profile():
    profile = build_host_profile()
    profile.capabilities = derive_capabilities(profile)
    print(profile.model_dump_json(indent=2))


@app.command()
def capabilities():
    profile = build_host_profile()
    caps = derive_capabilities(profile)
    print(json.dumps(caps, indent=2))


@app.command()
def check_llm(
    task: str = typer.Argument("show disk usage")
):
    raw = parse_task_with_groq(task)

    print("RAW LLM OUTPUT:")
    print(json.dumps(raw, indent=2))

    validated = IntentSpec(**raw)

    print("\nVALIDATED INTENT:")
    print(validated.model_dump_json(indent=2))


    
@app.command()
def inspect(task: str):
    profile = build_host_profile()
    profile.capabilities = derive_capabilities(profile)

    raw = None
    try:
        raw = parse_task_with_groq(task)
    except Exception as e:
        raw = {"error": str(e)}

    intent = parse_task(task)
    plan = build_plan(intent, profile)

    print("PROFILE:")
    print(profile.model_dump_json(indent=2))

    print("\nCAPABILITIES:")
    print(json.dumps(profile.capabilities, indent=2))

    print("\nRAW LLM OUTPUT:")
    print(json.dumps(raw, indent=2, default=str))

    print("\nPARSED INTENT:")
    print(intent.model_dump_json(indent=2))

    print("\nPLAN:")
    print(plan.model_dump_json(indent=2))


@app.command()
def plan(task: str):
    profile = build_host_profile()
    profile.capabilities = derive_capabilities(profile)

    intent = parse_task(task)
    action_plan = build_plan(intent, profile)

    print(action_plan.model_dump_json(indent=2))


@app.command()
def run(task: str):
    profile = build_host_profile()
    profile.capabilities = derive_capabilities(profile)

    intent = parse_task(task)
    action_plan = build_plan(intent, profile)

    result = execute_plan(action_plan)

    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    app()