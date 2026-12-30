#!/usr/bin/env python3
"""Live-reload presentation, feedback server, and 2-tier anti-slop checker for show-dont-tell-skills.

Usage:
    python3 serve.py <session_dir_or_html> [--init] [--activate] [--output 03-overview/overview.html] [--title "My Topic"] [--port 8765]
    python3 serve.py <html_or_dir> --check [--offline] [--strict]

Features:
- ICM Numbered Pipeline & One-Tab Routing:
    docs/visual-spec/<slug>/
      CONTEXT.md                 (active: 01-vision/vision.html | 02-grill/index.html | 03-overview/overview.html)
      00-scene/STORYBOARD.md
      01-vision/vision.html
      02-grill/{DECISIONS.md, index.html, feedback.json}
      03-overview/overview.html
  `GET /` reads `active:` from `CONTEXT.md` so one browser tab automatically follows the whole session.
- GET  /api/version          -> recursive fingerprint of watched session files (including `CONTEXT.md`) for live reload.
- GET  /api/feedback?page=.. -> returns page-scoped notes from `02-grill/feedback.json` (or `feedback.json`).
- POST /api/feedback?page=.. -> validates origin + JSON, writes atomically.
- `--check`                  -> hardened static guardrails + rendered `impeccable detect --viewport 1400x820` on `file://`.
"""

from __future__ import annotations

import argparse
import errno
from html import escape as html_escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import mimetypes
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import threading
from urllib.parse import parse_qs, unquote, urlparse

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"
IMPECCABLE_VERSION = "4.13.21"
MAX_FEEDBACK_BYTES = 1_048_576  # 1 MiB
WATCHED_EXTS = {".html", ".css", ".js", ".svg"}
EXTRA_MIME_TYPES = {
    ".html": "text/html",
    ".css": "text/css",
    ".js": "application/javascript",
    ".mjs": "application/javascript",
    ".json": "application/json",
    ".svg": "image/svg+xml",
    ".woff2": "font/woff2",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
}

CREAM_HEXES = ("#efece6", "#fcfbf8", "#faf8f5", "#f8f6f1", "#f7f5f0", "#f5f0e8")
OVERUSED_FONTS = (
    "inter",
    "roboto",
    "fraunces",
    "geist",
    "plus jakarta sans",
    "space grotesk",
)
EMOJI_UI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u26FF]")
ACTIVE_LINE_RE = re.compile(
    r"""^\s*(?:[-*]\s*)?(?:\*\*)?(?:active(?:\s+visual)?)\s*:\s*(?:\*\*)?\s*`?([A-Za-z0-9._/\-]+\.html)`?\s*$""",
    flags=re.I | re.M,
)

STARTER_STORYBOARD = """# {title} — Storyboard

> Written **before** HTML. Separate the **intended outcome** (what someone can see or decide in use) from the latest milestone and the process for getting there. Start with the end result in use before simulating workflow, tools, or edge cases.

## Step 1 · Set the Scene

- **Situation:** _Where are we right now, and what are we looking at?_
- **Problem / Stakes:** _Why does this matter, or what breaks today?_
- **Intended Outcome:** _What will someone be able to see or decide when this exists? (Distinct from the latest handoff task or workflow.)_
- **Contextually helpful (keep only what earns its place):** _Options, constraints, or the 1–3 persistent actors._

## Storyboard Table

| Step | 1. Message (One Point) | 2. Spotlight (1 Focus Only) | 3. Visual (Right Stage) | 4. Motion (One Transition) |
|---|---|---|---|---|
| **1. Set the scene** | Ground the viewer in Situation, Stakes & Intended Outcome | Opening brief | Situation, stakes, and what success enables | Target outcome enters Stage |
| **2. End result in use** | Show what someone can now see or decide | Target artifact or decision view | Finished outcome (before workflow, tools, or edge cases) | One smooth `SDT.transition()` move |
"""


def _default_template_and_output() -> tuple[Path | None, str]:
    """Pick the default starter template and ICM numbered relative output path for the current skill."""
    for tpl_name, out_rel in (
        ("vision.html", "01-vision/vision.html"),
        ("overview.html", "03-overview/overview.html"),
        ("deck.html", "02-grill/index.html"),
    ):
        candidate = TEMPLATES_DIR / tpl_name
        if candidate.is_file():
            return candidate, out_rel
    return None, "02-grill/index.html"


def _validate_rel_html(rel: str) -> str:
    clean = rel.strip().lstrip("/")
    parts = Path(clean).parts
    if not clean.endswith(".html") or not parts or any(p in ("", ".", "..") or p.startswith(".") for p in parts):
        raise ValueError(f"--output must be a safe relative .html path (got: {rel!r})")
    return Path(*parts).as_posix()


def _read_active_from_context(root: Path) -> str | None:
    """Read `active: <rel/file.html>` from `<root>/CONTEXT.md` if present and safe."""
    ctx_path = root / "CONTEXT.md"
    if not ctx_path.is_file():
        return None
    try:
        text = ctx_path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None
    match = ACTIVE_LINE_RE.search(text)
    if not match:
        return None
    rel = match.group(1).strip().lstrip("/")
    rel_parts = Path(rel).parts
    if not rel_parts or any(p.startswith(".") or p == ".." for p in rel_parts):
        return None
    candidate = (root / rel).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return None
    return Path(*rel_parts).as_posix() if candidate.is_file() else None


def set_active_in_context(session_dir: Path, active_rel: str, title: str | None = None) -> None:
    """Update `active: <rel/file.html>` in `<session_dir>/CONTEXT.md`, creating it if missing."""
    ctx_path = session_dir / "CONTEXT.md"
    if ctx_path.is_file():
        text = ctx_path.read_text(encoding="utf-8")
        if ACTIVE_LINE_RE.search(text):
            updated = ACTIVE_LINE_RE.sub(f"- **Active:** `{active_rel}`", text, count=1)
        else:
            updated = f"- **Active:** `{active_rel}`\n\n" + text
        ctx_path.write_text(updated, encoding="utf-8")
    else:
        heading = title or session_dir.name
        ctx_path.write_text(
            f"# {heading} — Session Context\n\n"
            f"- **Active:** `{active_rel}`\n"
            f"- **Storyboard:** `00-scene/STORYBOARD.md`\n"
            f"- **Decisions:** `02-grill/DECISIONS.md`\n",
            encoding="utf-8",
        )


def init_session(
    session_dir: Path,
    title: str,
    output_name: str | None = None,
    activate: bool = False,
) -> Path:
    """Create ICM stage HTML (plus 00-scene/STORYBOARD.md, CONTEXT.md, and DECISIONS.md when bundled) if missing."""
    session_dir.mkdir(parents=True, exist_ok=True)
    template_path, default_rel = _default_template_and_output()
    target_rel = _validate_rel_html(output_name) if output_name else default_rel

    if template_path is None:
        raise FileNotFoundError(
            f"No starter HTML template found in {TEMPLATES_DIR}. "
            "Run scripts/sync_skills.py or invoke serve.py from a visual skill folder."
        )

    # Ensure 00-scene/STORYBOARD.md exists for ICM Walk Test
    storyboard_path = session_dir / "00-scene" / "STORYBOARD.md"
    if not storyboard_path.exists():
        storyboard_path.parent.mkdir(parents=True, exist_ok=True)
        storyboard_path.write_text(STARTER_STORYBOARD.format(title=title), encoding="utf-8")

    out_path = session_dir / target_rel
    if not out_path.exists():
        out_path.parent.mkdir(parents=True, exist_ok=True)
        template = template_path.read_text(encoding="utf-8")
        out_path.write_text(
            template.replace("{{TITLE}}", html_escape(title)),
            encoding="utf-8",
        )

    decisions_template = TEMPLATES_DIR / "DECISIONS.md"
    decisions_path = session_dir / "02-grill" / "DECISIONS.md"
    if decisions_template.exists() and not decisions_path.exists():
        decisions_path.parent.mkdir(parents=True, exist_ok=True)
        template = decisions_template.read_text(encoding="utf-8")
        decisions_path.write_text(
            template.replace("{{TITLE}}", title),
            encoding="utf-8",
        )

    if activate or not (session_dir / "CONTEXT.md").exists():
        set_active_in_context(session_dir, target_rel, title=title)
    return out_path


def deck_version(session_dir: Path) -> str:
    """Fingerprint watched web files and CONTEXT.md recursively in session_dir."""
    parts: list[str] = []
    root = session_dir.resolve()
    try:
        candidates = sorted(root.rglob("*"), key=lambda p: str(p.relative_to(root)))
    except OSError:
        return "missing"

    for path in candidates:
        try:
            rel = path.relative_to(root)
        except ValueError:
            continue
        if any(part.startswith(".") for part in rel.parts):
            continue
        is_context = rel.as_posix() == "CONTEXT.md"
        if not is_context and path.suffix.lower() not in WATCHED_EXTS:
            continue
        try:
            if not path.is_file():
                continue
            stat = path.stat()
            parts.append(f"{rel.as_posix()}:{stat.st_mtime_ns}:{stat.st_size}")
        except OSError:
            continue
    return "|".join(parts) if parts else "missing"


def _strip_html_comments(html: str) -> str:
    return re.sub(r"<!--.*?-->", " ", html, flags=re.S)


def _strip_css_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", " ", css, flags=re.S)


def _strip_keyframes(css: str) -> str:
    """Remove @keyframes blocks so opacity animations do not trigger static contrast warnings."""
    out: list[str] = []
    i = 0
    pattern = re.compile(r"@(?:-\w+-)?keyframes\b", flags=re.I)
    while i < len(css):
        m = pattern.search(css, i)
        if not m:
            out.append(css[i:])
            break
        out.append(css[i : m.start()])
        brace = css.find("{", m.end())
        if brace == -1:
            break
        depth = 1
        j = brace + 1
        while j < len(css) and depth > 0:
            if css[j] == "{":
                depth += 1
            elif css[j] == "}":
                depth -= 1
            j += 1
        i = j
    return "".join(out)


def _extract_css_and_inline(html_no_comments: str) -> tuple[str, list[str]]:
    """Extract <style> CSS and inline style="..." / style='...' outside <script> tags."""
    style_blocks = re.findall(r"<style\b[^>]*>(.*?)</style>", html_no_comments, flags=re.I | re.S)
    no_scripts = re.sub(r"<script\b[^>]*>.*?</script>", " ", html_no_comments, flags=re.I | re.S)
    inline_styles: list[str] = []
    for match in re.finditer(r"""\bstyle\s*=\s*(?:"([^"]*)"|'([^']*)')""", no_scripts, flags=re.I):
        inline_styles.append(match.group(1) if match.group(1) is not None else match.group(2))
    cleaned_styles = "\n".join(_strip_css_comments(b) for b in style_blocks)
    cleaned_inline = [_strip_css_comments(s) for s in inline_styles]
    return cleaned_styles, cleaned_inline


def _strip_non_visible_for_markdown(html_no_comments: str) -> str:
    """Return visible HTML text excluding <style>, <script>, <code>, <pre>, <textarea>, and <title>."""
    cleaned = re.sub(
        r"<(style|script|code|pre|textarea|title)\b[^>]*>.*?</\1>",
        " ",
        html_no_comments,
        flags=re.I | re.S,
    )
    return re.sub(r"<[^>]+>", " ", cleaned)


def _check_side_tab_in_decls(decls: str) -> list[str]:
    """Detect thick one-sided accent stripes on cards/boxes while allowing plain table/tab underlines."""
    hits: list[str] = []
    has_radius = bool(re.search(r"border-radius\s*:", decls, flags=re.I))

    side_patterns = (
        r"border-(?:left|right|inline-start|inline-end)\s*:\s*(?:solid\s+)?([2-9]|\d{2,})(?:\.\d+)?px\b",
        r"border-(?:left|right|inline-start|inline-end)-width\s*:\s*([2-9]|\d{2,})(?:\.\d+)?px\b",
    )
    for pat in side_patterns:
        for m in re.finditer(pat, decls, flags=re.I):
            hits.append(m.group(0))

    if has_radius:
        for pat in (
            r"border-(?:top|bottom)\s*:\s*(?:solid\s+)?([3-9]|\d{2,})(?:\.\d+)?px\s+solid",
            r"border-(?:top|bottom)\s*:\s*solid\s+([3-9]|\d{2,})(?:\.\d+)?px",
            r"border-(?:top|bottom)-width\s*:\s*([3-9]|\d{2,})(?:\.\d+)?px",
        ):
            for m in re.finditer(pat, decls, flags=re.I):
                hits.append(m.group(0))

    return hits


def static_check_html(path: Path) -> list[str]:
    """Fast stdlib static anti-slop checks (offline fallback + quick guardrails)."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    no_comments = _strip_html_comments(text)
    style_css, inline_list = _extract_css_and_inline(no_comments)
    css_no_kf = _strip_keyframes(style_css)
    all_css = css_no_kf + "\n" + "\n".join(inline_list)
    findings: list[str] = []

    for block in re.findall(r"\{([^{}]*)\}", css_no_kf):
        for hit in _check_side_tab_in_decls(block):
            findings.append(
                f"{path}: [side-tab] {hit} — avoid one-sided thick accent stripes; use a full uniform border or solid leading badge"
            )
    for inline in inline_list:
        for hit in _check_side_tab_in_decls(inline):
            findings.append(
                f"{path}: [side-tab] {hit} — avoid one-sided thick accent stripes; use a full uniform border or solid leading badge"
            )

    css_lower = all_css.lower()
    for hex_code in CREAM_HEXES:
        if hex_code in css_lower:
            findings.append(
                f"{path}: [cream-palette] {hex_code} — avoid default warm cream/beige backgrounds; use crisp cool slate (#f2f4f7)"
            )

    font_var_map: dict[str, str] = {}
    for m in re.finditer(r"(--font[a-z0-9_-]*)\s*:\s*([^;}{]+)", all_css, flags=re.I):
        var_name = m.group(1).strip().lower()
        val = m.group(2).strip()
        font_var_map[var_name] = val
        first_font = val.split(",")[0].strip().strip("\"'").lower()
        if first_font in OVERUSED_FONTS:
            findings.append(
                f"{path}: [overused-font] {var_name} uses '{first_font}' — use IBM Plex Sans / IBM Plex Mono instead"
            )

    for m in re.finditer(r"font-family\s*:\s*([^;}{]+)", all_css, flags=re.I):
        raw_val = m.group(1).strip()
        var_ref = re.match(r"var\(\s*(--[a-z0-9_-]+)", raw_val, flags=re.I)
        if var_ref:
            resolved = font_var_map.get(var_ref.group(1).lower(), "")
            first_font = resolved.split(",")[0].strip().strip("\"'").lower()
            if first_font in OVERUSED_FONTS and var_ref.group(1).lower() not in font_var_map:
                findings.append(
                    f"{path}: [overused-font] primary font '{first_font}' — use IBM Plex Sans / IBM Plex Mono instead"
                )
        else:
            first_font = raw_val.split(",")[0].strip().strip("\"'").lower()
            if first_font in OVERUSED_FONTS:
                findings.append(
                    f"{path}: [overused-font] primary font '{first_font}' — use IBM Plex Sans / IBM Plex Mono instead"
                )

    for link in re.findall(r"""https?://fonts\.googleapis\.com/css2\?[^"'>\s]+""", no_comments, flags=re.I):
        for fam in re.findall(r"family=([^:&]+)", link, flags=re.I):
            fam_clean = unquote(fam).replace("+", " ").strip().lower()
            if fam_clean in OVERUSED_FONTS:
                findings.append(
                    f"{path}: [overused-font] Google Fonts loads '{fam_clean}' — use IBM Plex Sans / IBM Plex Mono instead"
                )

    for m in re.finditer(r"opacity\s*:\s*(0?\.(?:0\d+|[1-5]\d*)|[1-5]\d?%)\b", all_css, flags=re.I):
        findings.append(
            f"{path}: [low-contrast-opacity] {m.group(0)} — dim unchanged items with recessed surfaces (#e6ebf2) + #475569 text instead of low opacity"
        )

    for m in re.finditer(r"font-size\s*:\s*(\d+(?:\.\d+)?)(px|rem)\b", all_css, flags=re.I):
        val = float(m.group(1))
        unit = m.group(2).lower()
        px_equiv = val * 16.0 if unit == "rem" else val
        if px_equiv < 12.0:
            findings.append(
                f"{path}: [undersized-ui-text] {m.group(0)} — enforce >= 12px for UI labels and >= 13px for body copy"
            )

    visible = _strip_non_visible_for_markdown(no_comments)
    if re.search(r"```|`[^`\n]{1,1200}`", visible):
        findings.append(
            f"{path}: [raw-markdown] leaked backticks in visible HTML — use <code>...</code> or plain text"
        )

    no_scripts = re.sub(r"<(style|script)\b[^>]*>.*?</\1>", " ", no_comments, flags=re.I | re.S)
    if EMOJI_UI_RE.search(no_scripts):
        findings.append(
            f"{path}: [emoji-ui-icon] emoji found in HTML UI — use clean text or geometric glyphs (✓, ✎, ←, →, ▶) instead"
        )

    return findings


def _parse_impeccable_json(raw_stdout: str) -> list[str] | None:
    """Parse `impeccable detect --json` output into concise finding strings, or None if not JSON."""
    text = raw_stdout.strip()
    if not text:
        return []
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return None

    parsed: list[str] = []
    if isinstance(data, dict):
        items = data.get("findings") or data.get("issues") or data.get("results") or []
        if isinstance(items, list):
            for item in items:
                if isinstance(item, dict):
                    severity = str(item.get("severity", "")).lower()
                    if severity in ("info", "note"):
                        continue
                    rule = item.get("rule") or item.get("id") or item.get("type") or "impeccable"
                    msg = item.get("message") or item.get("description") or json.dumps(item)
                    src = item.get("file") or item.get("url") or item.get("target") or ""
                    prefix = f"{src}: " if src else ""
                    parsed.append(f"{prefix}[impeccable:{rule}] {msg}")
                else:
                    parsed.append(f"[impeccable] {item}")
        elif isinstance(data.get("files"), list):
            for fentry in data["files"]:
                src = fentry.get("file") or fentry.get("url") or ""
                for item in fentry.get("findings", []):
                    rule = item.get("rule") or item.get("id") or "impeccable"
                    msg = item.get("message") or str(item)
                    parsed.append(f"{src}: [impeccable:{rule}] {msg}")
    elif isinstance(data, list):
        for item in data:
            parsed.append(f"[impeccable] {item}")
    return parsed


def _run_impeccable(html_files: list[Path], rendered: bool = True, timeout_s: int = 60) -> tuple[list[str], str | None, str]:
    """Run impeccable detect (rendered file:// by default). Returns (findings, warning, engine_label)."""
    impeccable_bin = shutil.which("impeccable")
    npx_path = shutil.which("npx")
    if not impeccable_bin and not npx_path:
        return [], "Node/npx not found — ran static checks only", "static only (npx unavailable)"

    targets = [p.resolve().as_uri() if rendered else str(p.resolve()) for p in html_files]
    extra_flags = ["--json", "--no-design-system"]
    if rendered:
        extra_flags.extend(["--viewport", "1400x820"])

    if impeccable_bin:
        cmd = [impeccable_bin, "detect", *extra_flags, *targets]
    else:
        assert npx_path is not None
        cmd = [npx_path, "--no-install", "impeccable", "detect", *extra_flags, *targets]

    engine = "static + impeccable detect (rendered 1400x820)" if rendered else "static + impeccable detect (file)"

    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s)
        if not impeccable_bin and proc.returncode != 0 and proc.returncode != 2:
            stderr_low = (proc.stderr or "").lower()
            if "could not determine executable" in stderr_low or "not found" in stderr_low or "enoent" in stderr_low or proc.returncode == 1:
                assert npx_path is not None
                cmd = [npx_path, "--yes", f"impeccable@{IMPECCABLE_VERSION}", "detect", *extra_flags, *targets]
                proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s)
    except subprocess.TimeoutExpired:
        return [], f"impeccable detect timed out after {timeout_s}s — re-run with --offline for fast static checks", "static only (impeccable timeout)"
    except OSError as exc:
        return [], f"impeccable detect failed to launch ({exc}) — re-run with --offline", "static only (impeccable error)"

    if proc.returncode == 0:
        return [], None, engine

    if proc.returncode == 2:
        parsed = _parse_impeccable_json(proc.stdout)
        if parsed:
            return parsed, None, engine
        output = (proc.stdout + "\n" + proc.stderr).strip()
        return [f"[impeccable detect]\n{output}"], None, engine

    err_snippet = (proc.stderr or proc.stdout or f"exit code {proc.returncode}").strip().splitlines()
    summary = err_snippet[-1] if err_snippet else f"exit code {proc.returncode}"
    return (
        [],
        f"impeccable detect unavailable ({summary}) — ran static checks only (pass --offline to silence or --strict to fail)",
        "static only (impeccable unavailable)",
    )


def check_visuals(
    target: Path,
    use_impeccable: bool = True,
    rendered: bool = True,
    strict: bool = False,
) -> tuple[list[str], str]:
    """Run hardened static checks + optional rendered `impeccable detect`."""
    target = target.resolve()
    if target.is_file():
        html_files = [target]
    elif target.is_dir():
        html_files = sorted(p for p in target.rglob("*.html") if ".git" not in p.parts)
    else:
        return [f"Path not found: {target}"], "error"

    if not html_files:
        return [f"No HTML files found in {target}"], "none"

    findings: list[str] = []
    for path in html_files:
        findings.extend(static_check_html(path))

    if not use_impeccable:
        return findings, "static (--offline)"

    imp_findings, warning, engine = _run_impeccable(html_files, rendered=rendered)
    findings.extend(imp_findings)
    if warning:
        if strict:
            findings.append(f"[impeccable-strict] {warning}")
        else:
            print(f"Warning: {warning}", file=sys.stderr)
    return findings, engine


def _sanitize_page_key(raw_page: str | None, default_page: str) -> str:
    if not raw_page:
        return default_page
    name = Path(unquote(raw_page)).name
    if not name or name.startswith(".") or "/" in name or "\\" in name:
        return default_page
    return name


def _feedback_path_for(root: Path) -> Path:
    """Use `02-grill/feedback.json` in ICM sessions, falling back to `<root>/feedback.json` for flat sessions."""
    grill_dir = root / "02-grill"
    if grill_dir.is_dir():
        return grill_dir / "feedback.json"
    return root / "feedback.json"


def _read_feedback_store(feedback_path: Path) -> dict:
    if not feedback_path.exists():
        return {"pages": {}}
    try:
        raw = json.loads(feedback_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {"pages": {}}
    if not isinstance(raw, dict):
        return {"pages": {}}
    if "pages" not in raw or not isinstance(raw["pages"], dict):
        legacy_slides = raw.get("slides") if isinstance(raw.get("slides"), dict) else {}
        return {"pages": {"index.html": {"slides": legacy_slides, "updatedAt": raw.get("updatedAt", "")}}}
    return raw


def _write_feedback_store(feedback_path: Path, store: dict) -> None:
    feedback_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = feedback_path.with_name(f".{feedback_path.name}.tmp.{os.getpid()}")
    tmp_path.write_text(
        json.dumps(store, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    os.replace(tmp_path, feedback_path)


def _pick_default_entry(root: Path, preferred: str | None = None) -> str | None:
    """Resolve the active HTML for `/` — CONTEXT.md `active:` wins so one tab follows the session."""
    ctx_active = _read_active_from_context(root)
    if ctx_active:
        return ctx_active
    if preferred and (root / preferred).is_file():
        return Path(preferred).as_posix()
    for rel in (
        "02-grill/index.html",
        "01-vision/vision.html",
        "03-overview/overview.html",
        "index.html",
        "vision.html",
        "overview.html",
    ):
        if (root / rel).is_file():
            return rel
    htmls = sorted(
        p.relative_to(root).as_posix()
        for p in root.rglob("*.html")
        if p.is_file() and not any(part.startswith(".") for part in p.relative_to(root).parts)
    )
    if len(htmls) == 1:
        return htmls[0]
    return None


def _render_dir_index(root: Path) -> bytes:
    htmls = sorted(
        p.relative_to(root).as_posix()
        for p in root.rglob("*.html")
        if p.is_file() and not any(part.startswith(".") for part in p.relative_to(root).parts)
    )
    items = "\n".join(
        f'<li><a href="/{html_escape(name)}">{html_escape(name)}</a></li>'
        for name in htmls
    ) or "<li>No HTML visuals in this session folder yet.</li>"
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Session Visuals</title>
<style>
body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: #f2f4f7; color: #0f172a; padding: 32px; }}
main {{ max-width: 640px; margin: 0 auto; background: #fff; border: 1px solid #cbd5e1; border-radius: 10px; padding: 24px; }}
h1 {{ margin: 0 0 12px; font-size: 20px; }} ul {{ margin: 0; padding-left: 20px; line-height: 1.8; }}
a {{ color: #c2410c; font-weight: 600; text-decoration: none; }} a:hover {{ text-decoration: underline; }}
</style></head><body><main><h1>Session Visuals</h1><ul>{items}</ul></main></body></html>"""
    return doc.encode("utf-8")


def make_handler(session_dir: Path, default_entry: str | None = None):
    root = session_dir.resolve()
    feedback_lock = threading.Lock()

    class DeckHandler(BaseHTTPRequestHandler):
        def _is_allowed_origin(self) -> bool:
            origin = self.headers.get("Origin")
            if not origin:
                return True
            parsed = urlparse(origin)
            return parsed.scheme == "http" and parsed.hostname in ("127.0.0.1", "localhost")

        def _send_bytes(self, code: int, body: bytes, content_type: str, head_only: bool = False) -> None:
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            if not head_only:
                self.wfile.write(body)

        def _send_json(self, code: int, payload: object, head_only: bool = False) -> None:
            body = json.dumps(payload, indent=2, ensure_ascii=False).encode("utf-8")
            self._send_bytes(code, body, "application/json; charset=utf-8", head_only=head_only)

        def _handle_read(self, head_only: bool = False) -> None:
            parsed = urlparse(self.path)
            path = unquote(parsed.path)
            query = parse_qs(parsed.query)

            if path == "/api/version":
                active = _pick_default_entry(root, preferred=default_entry)
                self._send_json(200, {"version": deck_version(root), "active": active or ""}, head_only=head_only)
                return

            if path == "/api/feedback":
                active_default = _pick_default_entry(root, preferred=default_entry) or "index.html"
                page_key = _sanitize_page_key(query.get("page", [None])[0], Path(active_default).name)
                feedback_path = _feedback_path_for(root)
                with feedback_lock:
                    store = _read_feedback_store(feedback_path)
                page_data = store["pages"].get(page_key, {"slides": {}})
                payload = {
                    "page": page_key,
                    "slides": page_data.get("slides", {}),
                    "updatedAt": page_data.get("updatedAt", ""),
                }
                self._send_json(200, payload, head_only=head_only)
                return

            if path in ("", "/"):
                entry = _pick_default_entry(root, preferred=default_entry)
                if entry is None:
                    self._send_bytes(200, _render_dir_index(root), "text/html; charset=utf-8", head_only=head_only)
                    return
                rel = entry
            else:
                rel = path.lstrip("/")

            rel_parts = Path(rel).parts
            if any(part.startswith(".") for part in rel_parts):
                self.send_error(403)
                return

            candidate = (root / rel).resolve()
            try:
                candidate.relative_to(root)
            except ValueError:
                self.send_error(403)
                return

            if not candidate.exists() or not candidate.is_file():
                self.send_error(404)
                return

            mime = EXTRA_MIME_TYPES.get(candidate.suffix.lower()) or mimetypes.guess_type(str(candidate))[0]
            content_type = mime or "application/octet-stream"
            if content_type.startswith("text/") or content_type == "application/javascript":
                content_type += "; charset=utf-8"
            self._send_bytes(200, candidate.read_bytes(), content_type, head_only=head_only)

        def do_GET(self) -> None:
            self._handle_read(head_only=False)

        def do_HEAD(self) -> None:
            self._handle_read(head_only=True)

        def do_POST(self) -> None:
            parsed = urlparse(self.path)
            if parsed.path != "/api/feedback":
                self.send_error(404)
                return
            if not self._is_allowed_origin():
                self._send_json(403, {"ok": False, "error": "Forbidden cross-origin request"})
                return

            ctype = (self.headers.get("Content-Type") or "").split(";")[0].strip().lower()
            if ctype and ctype != "application/json":
                self._send_json(415, {"ok": False, "error": "Content-Type must be application/json"})
                return

            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                self._send_json(400, {"ok": False, "error": "Invalid Content-Length"})
                return
            if length < 0 or length > MAX_FEEDBACK_BYTES:
                self._send_json(413, {"ok": False, "error": "Payload too large or invalid"})
                return

            try:
                raw = self.rfile.read(length).decode("utf-8")
                data = json.loads(raw)
            except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
                self._send_json(400, {"ok": False, "error": "Invalid JSON payload"})
                return

            if not isinstance(data, dict):
                self._send_json(400, {"ok": False, "error": "Payload must be a JSON object"})
                return

            query = parse_qs(parsed.query)
            raw_page = query.get("page", [None])[0] or (data.get("page") if isinstance(data.get("page"), str) else None)
            active_default = _pick_default_entry(root, preferred=default_entry) or "index.html"
            page_key = _sanitize_page_key(raw_page, Path(active_default).name)
            slides = data.get("slides") if isinstance(data.get("slides"), dict) else {}
            feedback_path = _feedback_path_for(root)

            with feedback_lock:
                store = _read_feedback_store(feedback_path)
                store["pages"][page_key] = {
                    "slides": slides,
                    "updatedAt": data.get("updatedAt", ""),
                }
                _write_feedback_store(feedback_path, store)

            self._send_json(200, {"ok": True, "page": page_key, "file": feedback_path.relative_to(root).as_posix()})

        def log_message(self, fmt: str, *args) -> None:
            if args and "/api/version" in str(args[0]):
                return
            sys.stderr.write(f"[show-dont-tell] {fmt % args}\n")

    return DeckHandler


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Live-reload presentation, feedback server, and 2-tier anti-slop checker"
    )
    parser.add_argument("target", type=Path, help="Session folder or HTML file to serve or check")
    parser.add_argument("--init", action="store_true", help="Create ICM stage HTML (plus STORYBOARD.md, CONTEXT.md, DECISIONS.md) if missing")
    parser.add_argument("--init-only", action="store_true", help="Initialize files and exit without starting server")
    parser.add_argument("--activate", action="store_true", help="Update active: <rel/file.html> in CONTEXT.md so / serves it")
    parser.add_argument("--output", default=None, help="Relative output path when using --init (e.g. 03-overview/overview.html)")
    parser.add_argument("--check", action="store_true", help="Run anti-slop quality gate (static + rendered impeccable detect)")
    parser.add_argument("--offline", action="store_true", help="With --check, run fast built-in static checks only (skip npx impeccable)")
    parser.add_argument("--strict", action="store_true", help="With --check, fail if impeccable detect cannot run")
    parser.add_argument("--title", default="Visual Spec", help="Title used when initializing starter files")
    parser.add_argument("--port", type=int, default=8765, help="Local port (default: 8765; 0 picks a free port)")
    args = parser.parse_args()

    if args.check:
        findings, engine = check_visuals(
            args.target,
            use_impeccable=not args.offline,
            rendered=True,
            strict=args.strict,
        )
        if findings:
            print(f"Anti-slop check FAILED ({engine}) — {len(findings)} issue(s):\n", file=sys.stderr)
            for item in findings:
                print(f"- {item}", file=sys.stderr)
            return 2
        print(f"Anti-slop check PASSED (0 findings via {engine}).")
        return 0

    resolved_target = args.target.resolve()
    default_entry: str | None = None
    if resolved_target.is_file():
        session_dir = resolved_target.parent
        default_entry = resolved_target.name
    else:
        session_dir = resolved_target

    if args.init or args.init_only:
        try:
            created = init_session(
                session_dir,
                args.title,
                output_name=args.output,
                activate=args.activate,
            )
            default_entry = created.relative_to(session_dir).as_posix()
        except (FileNotFoundError, ValueError) as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1

    if args.init_only:
        print(f"Initialized {default_entry} in {session_dir}")
        return 0

    try:
        server = ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(session_dir, default_entry=default_entry))
    except OSError as exc:
        if exc.errno == errno.EADDRINUSE:
            print(
                f"Error: port {args.port} is already in use. "
                "If a server is already running for this session, use --init-only or pick another --port.",
                file=sys.stderr,
            )
            return 1
        raise

    bound_port = server.server_address[1]
    active = _pick_default_entry(session_dir, preferred=default_entry)
    print(f"Live session URL:  http://127.0.0.1:{bound_port}/")
    if active:
        print(f"Active visual:     {active}")
    print(f"Session folder:    {session_dir}")
    print(f"Feedback file:     {_feedback_path_for(session_dir)}")
    sys.stdout.flush()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
