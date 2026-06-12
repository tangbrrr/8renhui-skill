#!/usr/bin/env python3
"""Validate repository readiness for open-source distribution."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(1)


def require_file(path: str) -> Path:
    file_path = ROOT / path
    if not file_path.is_file():
        fail(f"Missing required file: {path}")
    return file_path


def read(path: str) -> str:
    return require_file(path).read_text(encoding="utf-8")


def frontmatter(path: str) -> dict[str, str]:
    text = read(path)
    if not text.startswith("---\n"):
        fail(f"Missing frontmatter: {path}")
    try:
        _, raw, _ = text.split("---", 2)
    except ValueError:
        fail(f"Malformed frontmatter: {path}")

    data: dict[str, str] = {}
    for line in raw.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def validate_open_source_files() -> None:
    required = [
        "LICENSE",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "CHANGELOG.md",
        "SECURITY.md",
        ".github/workflows/validate.yml",
    ]
    for path in required:
        require_file(path)

    license_text = read("LICENSE")
    if "MIT License" not in license_text or "tangbrrr" not in license_text:
        fail("LICENSE must be an MIT license attributed to tangbrrr.")


def validate_skill_metadata() -> None:
    data = frontmatter("skills/barenhui/SKILL.md")
    description = data.get("description", "")
    if not description.startswith("Use when "):
        fail("skills/barenhui/SKILL.md description must start with 'Use when '.")
    if any(term in description for term in ("本技能会", "召集", "提炼")):
        fail("Skill description should describe triggers, not summarize workflow.")
    if len(description) > 500:
        fail("Skill description should stay under 500 characters.")


def validate_plugin_manifest() -> None:
    manifest_path = require_file("plugin/barenhui/.codex-plugin/plugin.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    required_top = ["homepage", "repository", "license", "keywords"]
    missing = [key for key in required_top if key not in manifest]
    if missing:
        fail(f"plugin.json missing open-source metadata: {', '.join(missing)}")
    if manifest["license"] != "MIT":
        fail("plugin.json license must be MIT.")
    if not isinstance(manifest.get("keywords"), list) or len(manifest["keywords"]) < 5:
        fail("plugin.json keywords must contain at least five entries.")

    interface = manifest.get("interface", {})
    for key in ["websiteURL", "brandColor"]:
        if key not in interface:
            fail(f"plugin.json interface missing {key}.")


def validate_behavior_cases() -> None:
    case_dir = ROOT / "tests" / "behavior"
    if not case_dir.is_dir():
        fail("Missing behavior test fixtures: tests/behavior")

    cases = sorted(case_dir.glob("[0-9][0-9]-*.md"))
    if len(cases) < 5:
        fail("Expected at least five behavior pressure cases.")

    required_sections = [
        "## 用户请求",
        "## 期望行为",
        "## 禁止行为",
        "## 验收要点",
    ]
    aggregate = ""
    for case in cases:
        text = case.read_text(encoding="utf-8")
        aggregate += text + "\n"
        missing = [section for section in required_sections if section not in text]
        if missing:
            fail(f"{case.relative_to(ROOT)} missing sections: {', '.join(missing)}")
        checks = re.findall(r"^- \[ \]", text, flags=re.MULTILINE)
        if len(checks) < 3:
            fail(f"{case.relative_to(ROOT)} needs at least three acceptance checks.")

    for keyword in ["材料不足", "不要编造", "默认不整篇改写", "剧透", "高风险"]:
        if keyword not in aggregate:
            fail(f"Behavior cases must cover: {keyword}")


def main() -> None:
    validate_open_source_files()
    validate_skill_metadata()
    validate_plugin_manifest()
    validate_behavior_cases()
    print("Open-source readiness validation passed.")


if __name__ == "__main__":
    main()
