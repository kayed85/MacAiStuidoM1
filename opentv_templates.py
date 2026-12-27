"""OpenTV Featured Templates & Director Skills integration for Phosphene Storyboard."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LIB_DIR = ROOT / "opentv_library"
TEMPLATES_PATH = LIB_DIR / "featured_templates.json"
PROMPT_TEMPLATES_PATH = LIB_DIR / "prompt_templates.json"
SKILLS_DIR = LIB_DIR / "skills"


def load_featured_templates() -> dict:
    """Return all extracted OpenTV featured cases, community templates, and categories."""
    if not TEMPLATES_PATH.is_file():
        return {"featured_cases": [], "community_templates": [], "categories": []}
    return json.loads(TEMPLATES_PATH.read_text(encoding="utf-8"))


def load_prompt_templates() -> list[dict]:
    """Return all extracted OpenTV video/image prompt templates."""
    if not PROMPT_TEMPLATES_PATH.is_file():
        return []
    data = json.loads(PROMPT_TEMPLATES_PATH.read_text(encoding="utf-8"))
    return data if isinstance(data, list) else []


def list_director_skills() -> list[dict]:
    """List all 18 extracted OpenTV director skills from opentv_library/skills."""
    catalog = SKILLS_DIR / "catalog.json"
    if catalog.is_file():
        data = json.loads(catalog.read_text(encoding="utf-8"))
        return data.get("skills", [])
    return [{"id": p.name} for p in sorted(SKILLS_DIR.iterdir()) if p.is_dir()]


def get_skill_playbook(skill_id: str, max_chars: int = 1200) -> str:
    """Return concise director rules from opentv_library/skills/<id>/SKILL.md."""
    md = SKILLS_DIR / str(skill_id or "").strip() / "SKILL.md"
    if not md.is_file():
        return ""
    text = md.read_text(encoding="utf-8", errors="ignore")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            text = parts[2]
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("```")]
    return "\n".join(lines)[:max_chars]


def get_template_prompt_guide(template_id: str) -> str:
    """Return a concise director guide for a given OpenTV template or category."""
    data = load_featured_templates()
    for item in data.get("featured_cases", []) + data.get("community_templates", []):
        if item.get("id") == template_id:
            prompts = "\n".join(f"- {p}" for p in item.get("prompts", [])[:6])
            return f"Template: {item.get('title')}\n{item.get('subtitle')}\nReference shots:\n{prompts}"
    for cat in data.get("categories", []):
        if cat.get("id") == template_id:
            beats = " -> ".join(cat.get("structure", []))
            return f"Category: {cat.get('name')}\n4-Beat Structure: {beats}"
    return ""
