"""Local, read-only skill discovery. Never executes imported instructions."""
import argparse
import hashlib
import json
import re
import sqlite3
from pathlib import Path

NAME = re.compile(r"[a-z][a-z0-9-]{0,63}")
HEADER = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.S)
SOURCE = re.compile(r"<!-- Source: (https://github\.com/[^\s|]+)")
MAX_BYTES = 2_000_000

def parse(root, path):
    if path.is_symlink() or path.parent.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
        raise ValueError("unsafe path")
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("oversized definition")
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    match = HEADER.match(text)
    if not match:
        raise ValueError("missing frontmatter")
    def field(key):
        values = re.findall(r"^" + key + r":\s*([^\r\n]+)$", match[1], re.M)
        if len(values) != 1:
            raise ValueError("missing or duplicate " + key)
        value = values[0].strip()
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'") and value.endswith("'"):
            value = value[1:-1]
        if not isinstance(value, str) or not value.strip():
            raise ValueError("invalid " + key)
        return value.strip()
    name, description = field("name"), field("description")
    if not NAME.fullmatch(name) or name != path.parent.name:
        raise ValueError("name/path mismatch")
    if len(description) > 2000:
        raise ValueError("description too long")
    body = re.sub(r"<!--.*?-->", "", text[match.end():], flags=re.S)
    normalized = " ".join(body.casefold().split())
    if not normalized:
        raise ValueError("empty body")
    source = SOURCE.search(text)
    return (name, description, path.relative_to(root).as_posix(),
            hashlib.sha256(raw).hexdigest(), hashlib.sha256(normalized.encode()).hexdigest(),
            source[1] if source else "", "quarantined")

def build(root, db):
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        raise ValueError("invalid skill directory")
    rows, rejected, hashes, names = [], [], set(), set()
    for path in sorted(root.glob("*/SKILL.md")):
        try:
            row = parse(root, path)
            if row[0] in names or row[4] in hashes:
                raise ValueError("duplicate name or normalized body")
            names.add(row[0]); hashes.add(row[4]); rows.append(row)
        except (ValueError, UnicodeError, OSError) as exc:
            rejected.append({"path": str(path.relative_to(root)), "reason": str(exc)[:160]})
    with sqlite3.connect(db) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS skill_v1 (name TEXT PRIMARY KEY, description TEXT NOT NULL, path TEXT NOT NULL, sha256 TEXT NOT NULL, body_sha256 TEXT UNIQUE NOT NULL, source TEXT NOT NULL, status TEXT NOT NULL CHECK(status='quarantined'))")
        conn.execute("DELETE FROM skill_v1")
        conn.executemany("INSERT INTO skill_v1 VALUES (?,?,?,?,?,?,?)", rows)
    return {"discovered": len(rows)+len(rejected), "quarantined": len(rows), "rejected": rejected, "verified_executable": 0}

def search(db, query, limit=20):
    if not 1 <= limit <= 100 or len(query) > 200 or not query.strip():
        raise ValueError("invalid search")
    literal = query.strip().replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    with sqlite3.connect(db) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(r) for r in conn.execute(
            "SELECT name,description,path,status FROM skill_v1 WHERE name LIKE ? ESCAPE '\\' OR description LIKE ? ESCAPE '\\' ORDER BY name LIMIT ?",
            (f"%{literal}%", f"%{literal}%", limit))]
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db", default="skill-registry.sqlite3")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--root", default="skills")
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("--limit", type=int, default=20)
    a = p.parse_args()
    result = build(a.root, a.db) if a.cmd == "build" else search(a.db,a.query,a.limit)
    print(json.dumps(result, ensure_ascii=False, indent=2))
if __name__ == "__main__":
    main()
