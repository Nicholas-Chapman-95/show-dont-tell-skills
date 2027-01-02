"""Zero-dependency unit tests for show-dont-tell-skills packaging, server, security, and 2-tier anti-slop gate."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = REPO_ROOT / "skills"
VISION_DIR = SKILLS_DIR / "vision-simulator-with-visuals"
GRILL_DIR = SKILLS_DIR / "grill-with-visuals"
OVERVIEW_DIR = SKILLS_DIR / "alignment-overview-with-visuals"
COORD_DIR = SKILLS_DIR / "ai-alignment-with-visuals"
SYNC_SCRIPT = REPO_ROOT / "scripts" / "sync_skills.py"

FORBIDDEN_LOCAL_PATH_TOKENS = (
    "/Users/",
    "C:\\Users\\",
)


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


class TestVisualAlignmentSkills(unittest.TestCase):
    def test_flat_skill_layout_demos_and_assets_exist(self) -> None:
        self.assertTrue((REPO_ROOT / "shared" / "DESIGN.md").is_file())
        self.assertTrue((REPO_ROOT / "shared" / "MOTION.md").is_file())
        self.assertTrue((REPO_ROOT / "shared" / "STORYBOARD.md").is_file())
        self.assertTrue((REPO_ROOT / "shared" / "serve.py").is_file())
        self.assertTrue(SYNC_SCRIPT.is_file())

        self.assertTrue((SKILLS_DIR / "INDEX.md").is_file())
        self.assertTrue((SKILLS_DIR / "DESIGN.md").is_file())
        self.assertTrue((SKILLS_DIR / "MOTION.md").is_file())
        self.assertTrue((SKILLS_DIR / "STORYBOARD.md").is_file())
        self.assertTrue((COORD_DIR / "SKILL.md").is_file())

        expected_per_skill = {
            VISION_DIR: ("SKILL.md", "references/DESIGN.md", "references/MOTION.md", "references/STORYBOARD.md", "references/simulator-craft.md", "templates/vision.html", "scripts/serve.py"),
            GRILL_DIR: ("SKILL.md", "references/DESIGN.md", "references/MOTION.md", "references/STORYBOARD.md", "references/visual-choices.md", "templates/deck.html", "templates/DECISIONS.md", "scripts/serve.py"),
            OVERVIEW_DIR: ("SKILL.md", "references/DESIGN.md", "references/MOTION.md", "references/STORYBOARD.md", "references/overview-choices.md", "templates/overview.html", "scripts/serve.py"),
        }
        for sdir, rels in expected_per_skill.items():
            for rel in rels:
                self.assertTrue((sdir / rel).is_file(), f"Missing {sdir.name}/{rel}")

        # Obsolete duplicated files removed from alignment-overview-with-visuals
        self.assertFalse((OVERVIEW_DIR / "templates" / "deck.html").exists())
        self.assertFalse((OVERVIEW_DIR / "references" / "visual-choices.md").exists())

        # Examples & assets
        for rel in (
            "examples/how-it-works/index.html",
            "examples/before-after-comparison/index.html",
            "examples/vision-simulator-demo/vision.html",
            "examples/grill-with-visuals-demo/index.html",
            "examples/grill-with-visuals-demo/DECISIONS.md",
            "examples/alignment-overview-demo/overview.html",
            "assets/how-it-works-preview.png",
            "assets/before-after-comparison.png",
            "assets/vision-simulator-preview.png",
            "assets/grill-with-visuals-preview.png",
            "assets/alignment-overview-preview.png",
        ):
            self.assertTrue((REPO_ROOT / rel).is_file(), f"Missing {rel}")

    def test_shared_files_in_sync_and_skills_are_self_contained(self) -> None:
        proc = subprocess.run([sys.executable, str(SYNC_SCRIPT), "--check"], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

        # Forbid escaping ../ links inside every standalone skill directory
        for skill_dir in (COORD_DIR, VISION_DIR, GRILL_DIR, OVERVIEW_DIR):
            for md_file in skill_dir.rglob("*.md"):
                text = md_file.read_text(encoding="utf-8")
                self.assertIsNone(
                    re.search(r"\]\(\.\./", text),
                    f"Standalone install break: escaping '../' link in {md_file.relative_to(REPO_ROOT)}",
                )

        # Regression checks: INDEX.md has no banned Warm Editorial tokens, DECISIONS has no legacy skill name
        index_text = (SKILLS_DIR / "INDEX.md").read_text(encoding="utf-8")
        self.assertNotIn("#FCFBF8", index_text)
        self.assertNotIn("Warm Editorial", index_text)
        for p in (GRILL_DIR / "templates" / "DECISIONS.md", REPO_ROOT / "examples" / "grill-with-visuals-demo" / "DECISIONS.md"):
            self.assertNotIn("grill-me-with-visuals", p.read_text(encoding="utf-8"))

        # Verify canonical DESIGN.md tokens exist in all 3 starter templates
        for tpl in (
            VISION_DIR / "templates" / "vision.html",
            GRILL_DIR / "templates" / "deck.html",
            OVERVIEW_DIR / "templates" / "overview.html",
        ):
            css = tpl.read_text(encoding="utf-8")
            for token in ("--canvas:", "--surface:", "--recessed:", "--chrome:", "--ink:", "--muted:", "--accent:", "--red:", "--amber:", "--green:"):
                self.assertIn(token, css, f"Missing canonical token {token} in {tpl.relative_to(REPO_ROOT)}")
            self.assertNotIn("basecoat-css", css, f"Unexpected Basecoat CDN dependency in {tpl.relative_to(REPO_ROOT)}")

    def test_init_works_across_all_three_visual_skills_without_clobbering(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            session_dir = Path(tmp) / "auth-rotation"
            for skill_dir, expected_rel in (
                (VISION_DIR, "01-vision/vision.html"),
                (GRILL_DIR, "02-grill/index.html"),
                (OVERVIEW_DIR, "03-overview/overview.html"),
            ):
                proc = subprocess.run(
                    [sys.executable, str(skill_dir / "scripts" / "serve.py"), str(session_dir), "--init-only", "--activate", "--title", "Auth & Rotation"],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 0, f"{skill_dir.name} --init-only failed: {proc.stderr}")
                out_file = session_dir / expected_rel
                self.assertTrue(out_file.is_file(), f"Expected {expected_rel} from {skill_dir.name}")
                self.assertIn("Auth &amp; Rotation", out_file.read_text(encoding="utf-8"))

            self.assertTrue((session_dir / "CONTEXT.md").is_file())
            self.assertIn("03-overview/overview.html", (session_dir / "CONTEXT.md").read_text(encoding="utf-8"))
            self.assertTrue((session_dir / "00-scene" / "STORYBOARD.md").is_file())
            self.assertTrue((session_dir / "02-grill" / "DECISIONS.md").is_file())
            self.assertIn("# Auth & Rotation", (session_dir / "02-grill" / "DECISIONS.md").read_text(encoding="utf-8"))
            self.assertNotIn("Waiting for first decision", (session_dir / "03-overview" / "overview.html").read_text(encoding="utf-8"))

    def test_server_routing_page_scoped_feedback_and_security(self) -> None:
        serve = _load_module("visual_serve", GRILL_DIR / "scripts" / "serve.py")
        with tempfile.TemporaryDirectory() as tmp:
            session_dir = Path(tmp) / "checkout-rules"
            session_dir.mkdir(parents=True)
            (session_dir / "vision.html").write_text("<html><body>Vision Only</body></html>", encoding="utf-8")
            (session_dir / ".env").write_text("SECRET=1", encoding="utf-8")

            httpd = serve.ThreadingHTTPServer(("127.0.0.1", 0), serve.make_handler(session_dir))
            port = httpd.server_address[1]
            thread = threading.Thread(target=httpd.serve_forever, daemon=True)
            thread.start()
            try:
                base = f"http://127.0.0.1:{port}"

                # Smart `/` fallback serves vision.html when index.html is absent
                html = urllib.request.urlopen(base + "/").read().decode("utf-8")
                self.assertIn("Vision Only", html)

                # HEAD request works
                head_req = urllib.request.Request(base + "/", method="HEAD")
                with urllib.request.urlopen(head_req) as head_res:
                    self.assertEqual(head_res.status, 200)
                    self.assertEqual(head_res.headers.get("Cache-Control"), "no-store")

                # Live reload version changes on file edit
                v1 = json.loads(urllib.request.urlopen(base + "/api/version").read())["version"]
                (session_dir / "vision.html").write_text("<html><body>Vision Updated</body></html>", encoding="utf-8")
                v2 = json.loads(urllib.request.urlopen(base + "/api/version").read())["version"]
                self.assertNotEqual(v1, v2)

                # One-Tab ICM CONTEXT.md routing: `/` switches automatically across numbered stage folders
                (session_dir / "01-vision").mkdir(parents=True, exist_ok=True)
                (session_dir / "02-grill").mkdir(parents=True, exist_ok=True)
                (session_dir / "01-vision" / "vision.html").write_text("<html><body>ICM Vision</body></html>", encoding="utf-8")
                (session_dir / "02-grill" / "index.html").write_text("<html><body>ICM Grill</body></html>", encoding="utf-8")
                (session_dir / "CONTEXT.md").write_text("- **Active:** `01-vision/vision.html`\n", encoding="utf-8")
                self.assertIn("ICM Vision", urllib.request.urlopen(base + "/").read().decode("utf-8"))
                v3 = json.loads(urllib.request.urlopen(base + "/api/version").read())["version"]
                (session_dir / "CONTEXT.md").write_text("- **Active:** `02-grill/index.html`\n", encoding="utf-8")
                self.assertIn("ICM Grill", urllib.request.urlopen(base + "/").read().decode("utf-8"))
                v4 = json.loads(urllib.request.urlopen(base + "/api/version").read())["version"]
                self.assertNotEqual(v3, v4)

                # Page-scoped feedback prevents index.html and overview.html from clobbering each other
                for page, slide_id, note in (
                    ("index.html", "wip", "Bump oldest"),
                    ("overview.html", "replay", "10s grace looks solid"),
                ):
                    payload = json.dumps({"page": page, "slides": {slide_id: {"reaction": "good", "note": note}}}).encode("utf-8")
                    req = urllib.request.Request(
                        f"{base}/api/feedback?page={page}",
                        data=payload,
                        headers={"Content-Type": "application/json", "Origin": f"http://127.0.0.1:{port}"},
                        method="POST",
                    )
                    res = json.loads(urllib.request.urlopen(req).read())
                    self.assertTrue(res["ok"])
                    self.assertNotIn("/Users/", json.dumps(res))

                fb_index = json.loads(urllib.request.urlopen(base + "/api/feedback?page=index.html").read())
                fb_over = json.loads(urllib.request.urlopen(base + "/api/feedback?page=overview.html").read())
                self.assertEqual(fb_index["slides"]["wip"]["note"], "Bump oldest")
                self.assertEqual(fb_over["slides"]["replay"]["note"], "10s grace looks solid")

                # Cross-origin CSRF blocked
                csrf_req = urllib.request.Request(
                    base + "/api/feedback?page=index.html",
                    data=b'{"slides":{}}',
                    headers={"Content-Type": "application/json", "Origin": "https://evil.example"},
                    method="POST",
                )
                with self.assertRaises(urllib.error.HTTPError) as ctx:
                    urllib.request.urlopen(csrf_req)
                self.assertEqual(ctx.exception.code, 403)

                # Dotfiles and path traversal blocked
                for bad_path in ("/.env", "/../secret.txt"):
                    with self.assertRaises(urllib.error.HTTPError) as ctx:
                        urllib.request.urlopen(base + bad_path)
                    self.assertIn(ctx.exception.code, (403, 404))
            finally:
                httpd.shutdown()
                httpd.server_close()

    def test_repo_contains_zero_local_path_leaks(self) -> None:
        scanned_exts = {".py", ".md", ".yaml", ".yml", ".json", ".html", ".svg", ".toml", ".js", ".css"}
        ignored_dirs = {".git", ".venv", "__pycache__"}
        for path in REPO_ROOT.rglob("*"):
            if any(part in ignored_dirs for part in path.parts) or not path.is_file() or path.suffix.lower() not in scanned_exts:
                continue
            if path == Path(__file__).resolve():
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for forbidden in FORBIDDEN_LOCAL_PATH_TOKENS:
                self.assertNotIn(
                    forbidden,
                    text,
                    f"Public-readiness violation: found '{forbidden}' in {path.relative_to(REPO_ROOT)}",
                )

    def test_static_check_catches_real_slop_without_false_positives(self) -> None:
        serve = _load_module("visual_serve_static", GRILL_DIR / "scripts" / "serve.py")
        with tempfile.TemporaryDirectory() as tmp:
            # 1. Must catch all 7 rules (including --font-sans: "Inter", single-quoted style, 11.5px, emoji)
            bad = Path(tmp) / "slop.html"
            bad.write_text(
                """<!DOCTYPE html><html><head><style>
                :root { --font-sans: "Inter", sans-serif; }
                body { background: #efece6; font-family: var(--font-sans); }
                .card { border-radius: 8px; border-left: 4px solid #dc2626; opacity: 0.45; font-size: 11.5px; }
                </style></head><body><div style='border-left-width: 3px'>👍 Leaked `raw_token`</div></body></html>""",
                encoding="utf-8",
            )
            joined = "\n".join(serve.static_check_html(bad))
            for rule in (
                "[side-tab]",
                "[cream-palette]",
                "[overused-font]",
                "[low-contrast-opacity]",
                "[undersized-ui-text]",
                "[raw-markdown]",
                "[emoji-ui-icon]",
            ):
                self.assertIn(rule, joined, f"Expected static gate to catch {rule}")

            # 2. Must NOT false-positive on CSS comments, @keyframes opacity, plain table border-bottom, or <pre> backticks
            clean = Path(tmp) / "clean.html"
            clean.write_text(
                """<!DOCTYPE html><html><head><style>
                /* Never use Inter or #efece6 or border-left: 4px solid */
                @keyframes fade { from { opacity: 0.2; } to { opacity: 1; } }
                body { background: #f2f4f7; font-family: "IBM Plex Sans", sans-serif; font-size: 14px; }
                th { border-bottom: 2px solid #cbd5e1; font-size: 12px; }
                </style></head><body><pre>echo `date`</pre><p>Clean UI ✓</p></body></html>""",
                encoding="utf-8",
            )
            self.assertEqual(serve.static_check_html(clean), [])

    def test_outcome_first_guidance_present_in_coordinator_vision_and_storyboard(self) -> None:
        coord = (COORD_DIR / "SKILL.md").read_text(encoding="utf-8").lower()
        vision = (VISION_DIR / "SKILL.md").read_text(encoding="utf-8").lower()
        craft = (VISION_DIR / "references" / "simulator-craft.md").read_text(encoding="utf-8").lower()
        storyboard = (REPO_ROOT / "shared" / "STORYBOARD.md").read_text(encoding="utf-8").lower()
        vision_tpl = (VISION_DIR / "templates" / "vision.html").read_text(encoding="utf-8").lower()

        for label, text in (("coordinator", coord), ("vision", vision)):
            self.assertIn("intended outcome", text, f"{label} must define intended outcome")
            self.assertIn("milestone", text, f"{label} must distinguish latest milestone")
            self.assertIn("handoff", text, f"{label} must treat handoff next action as context")
            self.assertIn("end result in use", text, f"{label} must start storyboard with end result in use")

        self.assertIn("meaningful gaps", vision)
        self.assertIn("observed requests or activity are zero", vision)
        self.assertIn("end result in use", craft)
        self.assertIn("zero observed", craft)
        self.assertIn("end result in use", storyboard)
        self.assertIn("end result in use", (REPO_ROOT / "shared" / "serve.py").read_text(encoding="utf-8").lower())
        self.assertIn("end result in use", vision_tpl)

    def test_three_tier_ladder_product_surface_and_split_screen_upgrades(self) -> None:
        grill_skill = (GRILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        visual_choices = (GRILL_DIR / "references" / "visual-choices.md").read_text(encoding="utf-8")
        decisions_tpl = (GRILL_DIR / "templates" / "DECISIONS.md").read_text(encoding="utf-8")
        design_md = (REPO_ROOT / "shared" / "DESIGN.md").read_text(encoding="utf-8")
        vision_tpl = (VISION_DIR / "templates" / "vision.html").read_text(encoding="utf-8")
        deck_tpl = (GRILL_DIR / "templates" / "deck.html").read_text(encoding="utf-8")
        overview_tpl = (OVERVIEW_DIR / "templates" / "overview.html").read_text(encoding="utf-8")

        for label, text in (
            ("grill SKILL.md", grill_skill),
            ("visual-choices.md", visual_choices),
            ("DECISIONS.md template", decisions_tpl),
        ):
            self.assertIn("chat-sketch", text, f"{label} must document (chat-sketch)")
        self.assertIn("shape-matched", grill_skill.lower())
        self.assertIn("whole-block rule", visual_choices.lower())

        for label, text in (
            ("shared/DESIGN.md", design_md),
            ("vision.html", vision_tpl),
            ("deck.html", deck_tpl),
        ):
            self.assertIn(".product-surface", text, f"{label} must include .product-surface")

        for label, text in (("deck.html", deck_tpl), ("overview.html", overview_tpl)):
            for cls in (".code-block", ".diff-add", ".diff-del"):
                self.assertIn(cls, text, f"{label} must include {cls}")

        for label, text in (
            ("vision.html", vision_tpl),
            ("deck.html", deck_tpl),
            ("overview.html", overview_tpl),
        ):
            self.assertIn("@media (max-width: 860px)", text, f"{label} must include split-screen breakpoint")
            self.assertIn("@media (max-width: 640px)", text, f"{label} must include narrow split-screen breakpoint")
        self.assertIn("flex-direction: row", overview_tpl)

    def test_anti_slop_gate_passes_all_examples_and_templates_in_rendered_mode(self) -> None:
        serve = _load_module("visual_serve_check", GRILL_DIR / "scripts" / "serve.py")
        for target in (
            REPO_ROOT / "examples",
            VISION_DIR / "templates" / "vision.html",
            GRILL_DIR / "templates" / "deck.html",
            OVERVIEW_DIR / "templates" / "overview.html",
        ):
            findings, engine = serve.check_visuals(target, use_impeccable=True, rendered=True)
            self.assertEqual(
                findings,
                [],
                f"Rendered anti-slop gate failed for {target} ({engine}):\n" + "\n".join(findings),
            )


if __name__ == "__main__":
    unittest.main()
