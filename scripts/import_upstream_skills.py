#!/usr/bin/env python3
"""Import Claude Code Templates skill definitions into BanglaClaw.

By default, fetches the current public upstream catalog and adds at most 100
new, redistributable skills. Use --all for a reviewed initial backfill or
--source-dir to import from a local upstream checkout.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any

REPO = "davila7/claude-code-templates"
SKILL_JSON_ROOT = "dashboard/public/component-content/skills"
SKILL_MANIFEST = "dashboard/public/components/skills.json"
UPSTREAM_SKILL_ROOT = "cli-tool/components/skills"
INDEX_PATH = Path("third-party/claude-code-templates-skills.json")
MAX_DESCRIPTION = 500
MAX_NAME = 64
DAILY_IMPORT_LIMIT = 100
USER_AGENT = "BanglaClaw-Upstream-Skills-Importer/1.0"


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def http_json(url: str) -> Any:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def http_text(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8")


def safe_source_path(value: str) -> bool:
    parts = PurePosixPath(value).parts
    return (
        len(parts) == 2
        and all(part not in ("", ".", "..") for part in parts)
        and all(re.fullmatch(r"[a-zA-Z0-9_-]+", part) for part in parts)
    )


def load_local_source(root: Path) -> dict[str, Any]:
    root = root.resolve()
    manifest = json.loads((root / SKILL_MANIFEST).read_text(encoding="utf-8"))
    try:
        commit = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        commit = "local-unversioned"

    tree_paths = {
        p.relative_to(root).as_posix()
        for base in (root / SKILL_JSON_ROOT, root / UPSTREAM_SKILL_ROOT)
        if base.exists()
        for p in base.rglob("*")
        if p.is_file()
    }

    def get_skill(path: str) -> dict[str, Any] | None:
        source_file = root / SKILL_JSON_ROOT / f"{path}.json"
        if not source_file.is_file():
            return None
        return json.loads(source_file.read_text(encoding="utf-8"))

    def get_license(path: str, relative: str) -> bytes | None:
        source_file = root / relative
        if not source_file.is_file():
            return None
        return source_file.read_bytes()

    return {
        "commit": commit,
        "manifest": manifest,
        "tree_paths": tree_paths,
        "get_skill": get_skill,
        "get_license": get_license,
        "local_root": root,
    }


def load_remote_source() -> dict[str, Any]:
    api = f"https://api.github.com/repos/{REPO}"
    commit_data = http_json(f"{api}/commits/main")
    commit = commit_data["sha"]
    tree_data = http_json(f"{api}/git/trees/{commit}?recursive=1")
    if tree_data.get("truncated"):
        raise RuntimeError("The upstream GitHub tree response was truncated; refusing a partial import.")
    tree_paths = {entry["path"] for entry in tree_data.get("tree", []) if entry.get("type") == "blob"}
    raw = f"https://raw.githubusercontent.com/{REPO}/{commit}"
    manifest = json.loads(http_text(f"{raw}/{SKILL_MANIFEST}"))

    def get_skill(path: str) -> dict[str, Any] | None:
        source_path = f"{SKILL_JSON_ROOT}/{path}.json"
        if source_path not in tree_paths:
            return None
        return http_json(f"{raw}/{urllib.parse.quote(source_path, safe='/.-_')}")

    def get_license(path: str, relative: str) -> bytes | None:
        if relative not in tree_paths:
            return None
        request = urllib.request.Request(f"{raw}/{urllib.parse.quote(relative, safe='/.-_')}", headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.read()

    return {
        "commit": commit,
        "manifest": manifest,
        "tree_paths": tree_paths,
        "get_skill": get_skill,
        "get_license": get_license,
        "local_root": None,
    }


def slugify(value: str) -> str:
    value = value.lower().replace("_", "-")
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return re.sub(r"-+", "-", value).strip("-") or "skill"


def stable_runtime_name(item: dict[str, Any], used_names: set[str]) -> str:
    path = item["path"]
    category, source_name = path.split("/", 1)
    base = slugify(f"upstream-{category}-{item.get('name') or source_name}")
    identity = hashlib.sha256(path.encode("utf-8")).hexdigest()
    candidate = base[:MAX_NAME].rstrip("-")
    if len(base) > MAX_NAME or candidate in used_names:
        suffix = identity[:8]
        candidate = f"{base[:MAX_NAME - len(suffix) - 1].rstrip('-')}-{suffix}"
    counter = 0
    while candidate in used_names:
        counter += 1
        suffix = hashlib.sha256(f"{path}:{counter}".encode()).hexdigest()[:8]
        candidate = f"{base[:MAX_NAME - len(suffix) - 1].rstrip('-')}-{suffix}"
    return candidate


def short_description(value: str, fallback: str) -> str:
    text = " ".join((value or fallback).split())
    if len(text) <= MAX_DESCRIPTION:
        return text
    clipped = text[: MAX_DESCRIPTION - 1]
    boundary = clipped.rfind(" ")
    if boundary >= 350:
        clipped = clipped[:boundary]
    return clipped.rstrip(" ,;:-") + "…"


def triggers_for(item: dict[str, Any], duplicate_source_names: set[str]) -> list[str]:
    category, source_slug = item["path"].split("/", 1)
    original_name = str(item.get("name") or source_slug)
    phrase = re.sub(r"[-_]+", " ", original_name).strip().lower()
    category_phrase = re.sub(r"[-_]+", " ", category).strip().lower()
    triggers: list[str] = []
    if len(phrase.split()) >= 2 and original_name not in duplicate_source_names:
        triggers.append(phrase)
    specific = f"{category_phrase} {phrase}".strip()
    if specific and specific not in triggers:
        triggers.append(specific)
    return triggers or [f"{category_phrase} {source_slug.replace('-', ' ')}".strip()]


def frontmatter_body(content: str) -> str:
    match = re.match(r"\A\ufeff?---\r?\n.*?\r?\n---\r?\n?(.*)\Z", content, re.DOTALL)
    if not match:
        raise ValueError("source content is missing YAML frontmatter")
    body = match.group(1).strip()
    body = "\n".join(line.rstrip(" \t") for line in body.splitlines()).strip()
    if not body:
        raise ValueError("source skill has no instruction body")
    return body


def make_skill_markdown(item: dict[str, Any], content: str, runtime_name: str, duplicate_source_names: set[str], commit: str) -> str:
    description = short_description(str(item.get("description") or ""), str(item.get("name") or item["path"]))
    triggers = triggers_for(item, duplicate_source_names)
    category, source_slug = item["path"].split("/", 1)
    upstream_url = f"https://github.com/{REPO}/blob/{commit}/{SKILL_JSON_ROOT}/{item['path']}.json"
    lines = [
        "---",
        f"name: {json.dumps(runtime_name, ensure_ascii=False)}",
        f"description: {json.dumps(description, ensure_ascii=False)}",
        "version: 1.0.0",
        "triggers:",
    ]
    lines.extend(f"  - {json.dumps(trigger, ensure_ascii=False)}" for trigger in triggers)
    lines.extend([
        "---",
        "",
        f"<!-- Source: {upstream_url} | upstream category: {category} | upstream skill: {source_slug} -->",
        "",
        frontmatter_body(content),
        "",
    ])
    return "\n".join(lines)


def license_files(item: dict[str, Any], tree_paths: set[str]) -> list[str]:
    prefix = f"{UPSTREAM_SKILL_ROOT}/{item['path']}/"
    return sorted(
        p for p in tree_paths
        if p.startswith(prefix)
        and "/" not in p[len(prefix):]
        and Path(p).name.lower().startswith("license")
    )


def classify_license_text(text: str) -> str:
    lower = text.lower()
    if "proprietary" in lower or ("may not:" in lower and "distribute" in lower):
        return "restricted"
    if "apache license" in lower:
        return "Apache-2.0"
    if "mit license" in lower or "permission is hereby granted, free of charge" in lower:
        return "MIT"
    if "creative commons attribution" in lower or "cc-by-4.0" in lower:
        return "CC-BY-4.0"
    if "isc license" in lower or "permission to use, copy, modify, and/or distribute" in lower:
        return "ISC"
    return "unknown"


def exclusion_reason(
    item: dict[str, Any],
    skill_json_path: str,
    tree_paths: set[str],
    get_license: Any,
) -> str | None:
    license_name = str(item.get("license") or "").strip()
    if "proprietary" in license_name.lower():
        return "restricted-proprietary-license"
    notice_paths = license_files(item, tree_paths)
    if "complete terms" in license_name.lower() and not notice_paths:
        return "separate-license-terms-unavailable"
    if skill_json_path not in tree_paths:
        return "skill-content-missing-from-upstream-catalog"
    declared = license_name.lower()
    expected = {
        "mit": "MIT",
        "apache-2.0": "Apache-2.0",
        "cc-by-4.0": "CC-BY-4.0",
        "isc": "ISC",
    }.get(declared)
    # Fail closed: explicit recognized terms and an available matching notice.
    if expected is None:
        return "unrecognized-skill-license"
    if not notice_paths:
        return "separate-license-terms-unavailable"
    for notice_path in notice_paths:
        notice = get_license(item["path"], notice_path)
        if notice is None:
            return "separate-license-terms-unavailable"
        kind = classify_license_text(notice.decode("utf-8", errors="replace"))
        if kind == "restricted":
            return "restricted-skill-license"
        if kind == "unknown":
            return "unrecognized-skill-license"
        if expected and kind != expected:
            return "catalog-license-conflict"
    return None


def effective_license_name(item: dict[str, Any], notice_paths: list[str], get_license: Any) -> str:
    declared = str(item.get("license") or "").strip()
    if declared:
        return declared
    kinds = set()
    for notice_path in notice_paths:
        notice = get_license(item["path"], notice_path)
        if notice is not None:
            kind = classify_license_text(notice.decode("utf-8", errors="replace"))
            if kind not in {"unknown", "restricted"}:
                kinds.add(kind)
    if kinds:
        return f"{', '.join(sorted(kinds))} (per-skill license file retained)"
    return "MIT (upstream repository-level license; no per-skill exception listed)"


def read_existing_skill_names(skills_root: Path) -> set[str]:
    names: set[str] = set()
    if not skills_root.exists():
        return names
    for file in skills_root.glob("*/SKILL.md"):
        try:
            text = file.read_text(encoding="utf-8")
        except OSError:
            continue
        match = re.search(r"^name:\s*(?:['\"])?([a-z][a-z0-9-]{0,63})", text, re.MULTILINE)
        if match:
            names.add(match.group(1))
    return names


def remaining_daily_capacity(limit: int, imported_items: dict[str, dict[str, Any]], now: datetime | None = None) -> int:
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)
    today = current.astimezone(timezone.utc).date()
    used_today = 0
    for entry in imported_items.values():
        if entry.get("status") != "imported" or not entry.get("imported_at"):
            continue
        try:
            imported_at = datetime.fromisoformat(str(entry["imported_at"]).replace("Z", "+00:00"))
        except ValueError:
            continue
        if imported_at.tzinfo is None:
            imported_at = imported_at.replace(tzinfo=timezone.utc)
        if imported_at.astimezone(timezone.utc).date() == today:
            used_today += 1
    return max(0, min(limit, DAILY_IMPORT_LIMIT) - used_today)


def write_github_output(batch_id: str) -> None:
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as file:
            file.write(f"batch_id={batch_id}\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, help="local claude-code-templates checkout; otherwise fetch public upstream")
    parser.add_argument("--limit", type=int, default=100, help="maximum number of new skills to import today (1–100; default: 100)")
    parser.add_argument("--dry-run", action="store_true", help="report eligible additions without writing files")
    args = parser.parse_args()
    if args.limit < 1 or args.limit > DAILY_IMPORT_LIMIT:
        parser.error(f"--limit must be between 1 and {DAILY_IMPORT_LIMIT}")

    try:
        upstream = load_local_source(args.source_dir) if args.source_dir else load_remote_source()
    except (OSError, ValueError, urllib.error.URLError, KeyError, json.JSONDecodeError) as error:
        print(f"Unable to load upstream catalog: {error}", file=sys.stderr)
        return 2

    root = Path.cwd()
    skills_root = root / "skills"
    index_file = root / INDEX_PATH
    try:
        previous_index = json.loads(index_file.read_text(encoding="utf-8")) if index_file.exists() else {}
    except (OSError, json.JSONDecodeError) as error:
        print(f"Unable to read existing import index {INDEX_PATH}: {error}", file=sys.stderr)
        return 2

    previous_items = {entry["path"]: entry for entry in previous_index.get("items", []) if isinstance(entry, dict) and entry.get("path")}
    already_imported = {path for path, entry in previous_items.items() if entry.get("status") == "imported"}
    manifest = upstream["manifest"]
    get_skill = upstream["get_skill"]
    get_license = upstream["get_license"]
    paths_seen: set[str] = set()
    valid_items: list[dict[str, Any]] = []
    statuses: dict[str, dict[str, Any]] = {}
    tree_paths: set[str] = upstream["tree_paths"]

    for raw_item in manifest:
        if not isinstance(raw_item, dict) or not isinstance(raw_item.get("path"), str):
            continue
        item = dict(raw_item)
        source_path = item["path"]
        if not safe_source_path(source_path):
            statuses[source_path] = {"path": source_path, "name": item.get("name", ""), "status": "invalid-upstream-path", "license": item.get("license", "")}
            continue
        if source_path in paths_seen:
            statuses[source_path] = {"path": source_path, "name": item.get("name", ""), "status": "duplicate-manifest-entry", "license": item.get("license", "")}
            continue
        paths_seen.add(source_path)
        if source_path in already_imported:
            statuses[source_path] = previous_items[source_path]
            continue
        skill_json_path = f"{SKILL_JSON_ROOT}/{source_path}.json"
        reason = exclusion_reason(item, skill_json_path, tree_paths, get_license)
        if reason:
            previous = previous_items.get(source_path, {})
            statuses[source_path] = {
                **previous,
                "path": source_path,
                "name": item.get("name", ""),
                "category": source_path.split("/", 1)[0],
                "license": item.get("license", ""),
                "source_url": f"https://github.com/{REPO}/tree/main/{UPSTREAM_SKILL_ROOT}/{source_path}",
                "status": reason,
            }
            continue
        valid_items.append(item)

    now = datetime.now(timezone.utc).replace(microsecond=0)
    timestamp = now.isoformat()
    cap = remaining_daily_capacity(args.limit, previous_items, now)
    selected = valid_items[:cap]
    existing_names = read_existing_skill_names(skills_root)
    imported_this_run: list[dict[str, Any]] = []
    name_counts: dict[str, int] = {}
    for item in manifest:
        if isinstance(item, dict) and item.get("name"):
            name_counts[str(item["name"])] = name_counts.get(str(item["name"]), 0) + 1
    duplicate_source_names = {name for name, count in name_counts.items() if count > 1}
    used_names = set(existing_names)
    used_names.update(
        entry.get("runtime_name") for entry in previous_items.values()
        if entry.get("status") == "imported" and entry.get("runtime_name")
    )

    try:
        for item in selected:
            source_path = item["path"]
            payload = get_skill(source_path)
            if not isinstance(payload, dict) or not isinstance(payload.get("content"), str):
                statuses[source_path] = {
                    "path": source_path,
                    "name": item.get("name", ""),
                    "category": source_path.split("/", 1)[0],
                    "license": item.get("license", ""),
                    "source_url": f"https://github.com/{REPO}/tree/main/{UPSTREAM_SKILL_ROOT}/{source_path}",
                    "status": "skill-content-missing-from-upstream-catalog",
                }
                continue
            runtime_name = stable_runtime_name(item, used_names)
            used_names.add(runtime_name)
            skill_text = make_skill_markdown(item, payload["content"], runtime_name, duplicate_source_names, upstream["commit"])
            target_dir = skills_root / runtime_name
            target_file = target_dir / "SKILL.md"
            if target_dir.exists() and not target_file.exists():
                raise RuntimeError(f"Refusing to overwrite pre-existing directory: {target_dir}")
            if target_file.exists():
                raise RuntimeError(f"Refusing to overwrite pre-existing skill: {target_file}")

            raw_license = str(item.get("license") or "").strip()
            notice_paths = license_files(item, tree_paths)
            effective_license = effective_license_name(item, notice_paths, get_license)
            source_url = f"https://github.com/{REPO}/blob/{upstream['commit']}/{SKILL_JSON_ROOT}/{source_path}.json"
            record = {
                "path": source_path,
                "name": item.get("name", ""),
                "category": source_path.split("/", 1)[0],
                "runtime_name": runtime_name,
                "status": "imported",
                "license": effective_license,
                "upstream_license": raw_license,
                "author": item.get("author", "") or "",
                "source_url": source_url,
                "source_commit": upstream["commit"],
                "content_sha256": hashlib.sha256(payload["content"].encode("utf-8")).hexdigest(),
                "imported_at": timestamp,
            }
            record["license_files"] = [Path(path).name for path in notice_paths]
            if not args.dry_run:
                target_dir.mkdir(parents=True, exist_ok=False)
                target_file.write_text(skill_text, encoding="utf-8")
                for license_path in notice_paths:
                    license_name = Path(license_path).name
                    license_bytes = get_license(source_path, license_path)
                    if license_bytes is not None:
                        (target_dir / license_name).write_bytes(license_bytes)
            statuses[source_path] = record
            imported_this_run.append(record)
    except (OSError, ValueError, RuntimeError, urllib.error.URLError, json.JSONDecodeError) as error:
        print(f"Import stopped safely: {error}", file=sys.stderr)
        return 2

    # Preserve imported entries that have disappeared from the current upstream manifest.
    for old_path, old_entry in previous_items.items():
        if old_path not in paths_seen:
            statuses[old_path] = {**old_entry, "status": "removed-upstream-kept-locally"}

    # Mark eligible entries deferred by the per-run cap so the audit catalog explains the queue.
    selected_paths = {item["path"] for item in selected}
    for item in valid_items:
        if item["path"] not in selected_paths:
            old = previous_items.get(item["path"], {})
            statuses[item["path"]] = {
                **old,
                "path": item["path"],
                "name": item.get("name", ""),
                "category": item["path"].split("/", 1)[0],
                "license": effective_license_name(item, license_files(item, tree_paths), get_license),
                "source_url": f"https://github.com/{REPO}/tree/main/{UPSTREAM_SKILL_ROOT}/{item['path']}",
                "status": "pending-daily-limit",
            }

    index = {
        "schema_version": 1,
        "upstream": {
            "repository": f"https://github.com/{REPO}",
            "commit": upstream["commit"],
            "catalog_path": SKILL_MANIFEST,
            "checked_at": timestamp,
            "daily_addition_limit": DAILY_IMPORT_LIMIT,
        },
        "items": [statuses[key] for key in sorted(statuses)],
        "summary": {},
    }
    from collections import Counter
    counts = Counter(entry.get("status", "unknown") for entry in index["items"])
    index["summary"] = {
        "catalog_entries": len(index["items"]),
        "imported": counts.get("imported", 0),
        "pending": counts.get("pending-daily-limit", 0),
        "restricted_or_unavailable": sum(value for status, value in counts.items() if status not in {"imported", "pending-daily-limit", "removed-upstream-kept-locally"}),
    }

    additions = len(imported_this_run)
    if not args.dry_run and (additions or not index_file.exists()):
        index_file.parent.mkdir(parents=True, exist_ok=True)
        index_file.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if imported_this_run:
        batch_material = "\n".join(item["path"] for item in imported_this_run)
        batch_id = hashlib.sha256(batch_material.encode("utf-8")).hexdigest()[:12]
    else:
        batch_id = "none"
    write_github_output(batch_id)

    excluded = sum(1 for entry in statuses.values() if entry.get("status") in {
        "restricted-proprietary-license",
        "restricted-skill-license",
        "separate-license-terms-unavailable",
        "unrecognized-skill-license",
        "catalog-license-conflict",
        "skill-content-missing-from-upstream-catalog",
    })
    print(
        f"Imported {additions} new skill(s); {excluded} restricted/unavailable catalog item(s); "
        f"upstream commit {upstream['commit']}; batch {batch_id}."
    )
    if args.dry_run:
        print("Dry run: no skill or index files were written.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
