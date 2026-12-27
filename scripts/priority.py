"""Triage a dated sample separately from weekly star counts."""
from datetime import date, timedelta

# Read the upstream status notes again when removing a manual override.
OVERRIDES = {
    "wechat-article/wechat-article-exporter": "discontinued",
    "ycccccccy/echotrace": "discontinued",
    "marin-community/haliax": "moved to marin",
    "Hao0321/video-autopilot-kit": "retired",
    "microsoft/graphrag": "maintenance",
    "khoj-ai/khoj": "maintenance",
    "anthropics/FlashProve": "research-only",
    "anthropics/prompt-eng-interactive-tutorial": "retired material",
    "CopilotKit/OpenDuet": "moved to OpenBot",
}

LEVELS = {
    "A": ("Active · 10k+ stars", "高星活跃"),
    "B": ("Active · under 10k", "活跃观察"),
    "C": ("Monitor", "继续观察"),
    "R": ("Reference", "资料参考"),
    "D": ("Lower priority", "降低优先级"),
    "?": ("Check source", "待核实"),
}


def assess(name, item, end):
    if not item or "commits28" not in item:
        return "?", "unavailable"
    if item["archived"]:
        return "D", "archived"
    if name in OVERRIDES:
        return "D", OVERRIDES[name]
    if item["latest"][:10] < str(date.fromisoformat(end) - timedelta(days=89)):
        return "D", "90d quiet"
    if item["commits28"] == 0:
        return "R", "28d quiet"
    if item["commits28"] >= 20 and item["commits7"] >= 3:
        if item["filtered28"] >= 10 and item["filtered7"] >= 1 and item["days"] >= 4:
            return ("A" if item["stars"] >= 10000 else "B"), "active"
        return "C", "concentrated / automated"
    return "C", "below threshold"


def lookup(repo, snapshot):
    row = snapshot["repositories"].get(str(repo.get("id") or repo["full_name"]))
    if row and repo.get("archived"):
        return row, "D", "archived"
    level, reason = assess(repo["full_name"], row, snapshot["end"])
    return row, level, reason
