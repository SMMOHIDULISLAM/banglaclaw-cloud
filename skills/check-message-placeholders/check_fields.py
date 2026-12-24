"""Compare simple Python brace-format fields in paired messages from stdin."""
import json
import re
import sys
from collections import Counter
from string import Formatter


def fields(text):
    names = Counter()
    for literal, name, spec, conversion in Formatter().parse(text):
        if name is None:
            continue
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name) or spec or conversion:
            raise ValueError("requires format-specific review")
        names[name] += 1
    return names


def compare(row):
    result = {"id": row["id"]}
    if row.get("translation") is None:
        return dict(result, status="missing translation")
    try:
        source = fields(row["source"])
        translated = fields(row["translation"])
    except (TypeError, ValueError):
        return dict(result, status="manual review")
    return dict(result, status="match" if source == translated else "mismatch",
                missing=dict(source - translated), extra=dict(translated - source))


if __name__ == "__main__":
    records = json.load(sys.stdin)
    print(json.dumps([compare(record) for record in records], ensure_ascii=False))
