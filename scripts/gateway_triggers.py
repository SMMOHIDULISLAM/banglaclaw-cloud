"""Add missing gateway triggers to the container copy only."""
import json
import re
from pathlib import Path


def prepare(root):
    for path in Path(root).glob("*/SKILL.md"):
        text = path.read_text(encoding="utf-8")
        header, sep, body = text.partition("\n---\n")
        if not sep or not header.startswith("---\n"):
            raise ValueError(f"Invalid header in {path}")
        if not re.search(r"^triggers:", header, re.M):
            name = path.parent.name
            triggers = list(dict.fromkeys([name, name.replace("-", " ")]))
            path.write_text(header + "\ntriggers: " + json.dumps(triggers) + sep + body,
                            encoding="utf-8")


if __name__ == "__main__":
    prepare("skills")
