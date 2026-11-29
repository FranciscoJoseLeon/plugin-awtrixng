#!/usr/bin/env python3
"""
Monitors AWTRIX NG and AWTRIX 3 releases and API/documentation commits,
evaluates breaking-change impact on the Jeedom awtrixng plugin and
highlights new features that could be implemented.
"""

import json
import os
import re
import urllib.request
from pathlib import Path

REPOS = [
    ("AWTRIX NG", "Blueforcer/awtrix-ng"),
    ("AWTRIX 3", "Blueforcer/awtrix3"),
]

ROOT_DIR = Path(__file__).resolve().parent.parent
STATE_FILE = ROOT_DIR / "tools" / ".api_state.json"
REPORT_FILE = ROOT_DIR / "tools" / "last_api_report.md"
SUMMARY_FILE = ROOT_DIR / "tools" / "last_api_summary.txt"

IMPACT_PATTERNS = [
    (r"\b(breaking|deprecated|removed|incompatible|migration)\b", "Posible cambio incompatible / deprecado"),
    (r"(/api/v1/(device|notifications|apps|audio|display|settings))", "Menciona endpoints v1 usados por el plugin"),
    (r"(/api/(stats|notify|custom|sound|rtttl|screen|settings))", "Menciona endpoints legacy usados por el plugin"),
]

IMPROVEMENT_PATTERNS = [
    (r"\b(aht10|aht20|bme280|sht|sensor|temperature|humidity|lux)\b", "Nuevos sensores / telemetría"),
    (r"\b(script host|script|effects?\(\)|effect)\b", "Mejoras en scripts o efectos"),
    (r"\b(tts|voice|wake word|speech|audio)\b", "Mejoras de audio / voz / TTS"),
    (r"\b(max7219|awtrix_mono|matrix|display|icon)\b", "Nuevos tipos de matriz o pantalla"),
]


def fetch_json(url: str) -> dict | list:
    headers = {
        "User-Agent": "Jeedom-AwtrixNG-Watcher/2.0",
        "Accept": "application/vnd.github.v3+json",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def load_state() -> dict:
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_state(state: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def analyze_text(text: str) -> tuple[list[str], list[str]]:
    impacts = []
    improvements = []
    for pattern, desc in IMPACT_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            impacts.append(desc)
    for pattern, desc in IMPROVEMENT_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            improvements.append(desc)
    return list(dict.fromkeys(impacts)), list(dict.fromkeys(improvements))


def set_gh_output(name: str, value: str):
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"{name}={value}\n")


def main():
    state = load_state()
    changes_detected = False
    report = []
    short_lines = []
    latest_tags = []

    for label, repo in REPOS:
        repo_state = state.setdefault(repo, {})
        combined_text = []

        # 1. Latest Release
        try:
            rel = fetch_json(f"https://api.github.com/repos/{repo}/releases/latest")
            tag = rel.get("tag_name", "")
            if tag:
                latest_tags.append(f"{label}: {tag}")
            if tag and tag != repo_state.get("last_release_tag"):
                changes_detected = True
                repo_state["last_release_tag"] = tag
                body = (rel.get("body") or "").strip()
                combined_text.append(body)
                report.append(f"### 🚀 Nueva versión en {label} (`{repo}`): `{tag}`\n{body[:1800]}")
                short_lines.append(f"🚀 {label}: nueva versión {tag}")
        except Exception as e:
            print(f"Error checking {repo} release: {e}")

        # 2. Recent commits (API / docs / endpoints)
        try:
            commits = fetch_json(f"https://api.github.com/repos/{repo}/commits?per_page=10")
            last_sha = repo_state.get("last_commit_sha")
            new_commits = []
            for c in commits:
                if c["sha"] == last_sha:
                    break
                msg = c["commit"]["message"].splitlines()[0]
                combined_text.append(msg)
                new_commits.append(f"- [`{c['sha'][:7]}`]({c['html_url']}) {msg}")
            if commits:
                repo_state["last_commit_sha"] = commits[0]["sha"]
            if new_commits and last_sha:
                changes_detected = True
                report.append(f"### 📝 Commits recientes en {label} (`{repo}`):\n" + "\n".join(new_commits))
                short_lines.append(f"📝 {label}: {len(new_commits)} commit(s) nuevos")
        except Exception as e:
            print(f"Error checking {repo} commits: {e}")

        if combined_text:
            impacts, improvements = analyze_text("\n".join(combined_text))
            if impacts:
                report.append("**⚠️ Evaluación de impacto:**\n" + "\n".join(f"- {i}" for i in impacts))
                short_lines.append("⚠️ Impacto: " + "; ".join(impacts))
            else:
                report.append("**✅ Evaluación de impacto:** Sin cambios incompatibles detectados en los endpoints actuales del plugin.")
                short_lines.append("✅ Sin impacto incompatible detectado")
            if improvements:
                report.append("**💡 Posibles mejoras para implementar:**\n" + "\n".join(f"- {m}" for m in improvements))
                short_lines.append("💡 Mejoras: " + "; ".join(improvements))

    save_state(state)

    if changes_detected:
        REPORT_FILE.write_text("\n\n".join(report) + "\n", encoding="utf-8")
        SUMMARY_FILE.write_text("\n".join(short_lines) + "\n", encoding="utf-8")
        print("Changes detected in AWTRIX API / firmware.")
    else:
        print("No new AWTRIX API changes.")

    set_gh_output("changes_detected", "true" if changes_detected else "false")
    set_gh_output("summary_tags", ", ".join(latest_tags) or "AWTRIX")


if __name__ == "__main__":
    main()
