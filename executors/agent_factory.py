"""Native Bangla Claw agent composition. No file writes or model calls."""
import json
from pathlib import Path

NAMES = {
    "agent-create": "Build a reusable Bangla Claw agent from one or more supported skill names.",
    "agent-run": "Run one selected skill within a validated Bangla Claw agent profile.",
    "agent-test": "Exercise all skills of a Bangla Claw agent with synthetic sample inputs.",
}


def catalog():
    from executors.local import list_skills
    return {item["name"]: item for item in list_skills() if item["name"] not in NAMES}


def examples():
    return json.loads((Path(__file__).resolve().parents[1] / "studio/examples.json").read_text(encoding="utf8"))


def validate(agent):
    if not isinstance(agent, dict) or set(agent) != {"version", "name", "skills"}:
        raise ValueError("Invalid agent profile")
    name, skills = agent["name"], agent["skills"]
    if type(agent["version"]) is not int or agent["version"] != 1:
        raise ValueError("Unsupported agent version")
    if not isinstance(name, str) or not 1 <= len(name.strip()) <= 80 or not name.isprintable():
        raise ValueError("Choose a name of 1 to 80 characters")
    available = catalog()
    if (not isinstance(skills, list) or not 1 <= len(skills) <= len(available)
            or any(not isinstance(k, str) or k not in available for k in skills)
            or len(set(skills)) != len(skills)):
        raise ValueError("Select unique skills from the local catalog")
    return {"version": 1, "name": name.strip(), "skills": skills}


def execute(agent, skill, payload):
    if skill not in validate(agent)["skills"]:
        raise ValueError("Skill outside this agent")
    from executors.local import run
    return run(skill, payload)


def factory(name, data):
    if name == "agent-create" and set(data) == {"name", "skills"}:
        agent = validate({"version": 1, **data})
        modes = catalog()
        return {"agent": agent, "modes": {s: modes[s]["mode"] for s in agent["skills"]}}
    if name == "agent-run" and set(data) == {"agent", "skill", "payload"}:
        return execute(data["agent"], data["skill"], data["payload"])
    if name == "agent-test" and set(data) == {"agent"}:
        agent = validate(data["agent"])
        samples = examples()
        checks = {}
        for skill in agent["skills"]:
            try:
                execute(agent, skill, samples[skill])
                checks[skill] = "sample completed"
            except (KeyError, ValueError, ArithmeticError):
                checks[skill] = "sample failed or unavailable"
        return {"checks": checks, "synthetic": True, "live_integration_tested": False}
    raise ValueError("Invalid agent skill or arguments")
