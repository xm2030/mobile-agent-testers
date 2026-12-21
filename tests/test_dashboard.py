"""scripts/dashboard.py, offline: the demo run, the screen groups, what the server serves and writes (comments only)."""
import json
import shutil
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import dashboard  # noqa: E402
import dashboard_demo  # noqa: E402


class Run(unittest.TestCase):
    def setUp(self):
        self.root = dashboard_demo.write(Path(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, self.root, True)

    def test_every_tester_of_the_demo_has_a_valid_path(self):
        run = dashboard.load_run(self.root)
        self.assertEqual(sorted(p["trace"]["persona"]["id"] for p in run["personas"]), ["anna", "kenji", "lucas", "lucia", "map"])
        for p in run["personas"]:
            self.assertTrue(p["screens"])
            self.assertTrue(all("_tokens" not in s for s in p["screens"].values()))
            self.assertIn("lastScreen", p["trace"]["evidence"])

    def test_the_tablet_shows_the_same_screens_in_its_own_shape(self):
        run = dashboard.load_run(self.root)
        by = {p["trace"]["persona"]["id"]: p for p in run["personas"]}
        lucia = by["lucia"]
        self.assertEqual(lucia["trace"]["persona"]["context"]["device"], "Pixel Tablet, Android 14")
        self.assertEqual(next(s["evidence"]["size"] for s in lucia["trace"]["steps"] if "evidence" in s), [1600, 2400])
        self.assertEqual(lucia["screens"]["01"]["group"], by["anna"]["screens"]["01"]["group"])   # the welcome screen, wider
        taps = [s["action"]["target"] for s in lucia["trace"]["steps"] if s["action"]["kind"] == "tapOn"]
        self.assertIn({"text": "Get started"}, taps)

    def test_the_same_screen_in_two_languages_is_one_group(self):
        run = dashboard.load_run(self.root)
        by = {p["trace"]["persona"]["id"]: p for p in run["personas"]}
        self.assertEqual(by["anna"]["screens"]["01"]["group"], by["lucas"]["screens"]["01"]["group"])   # English and French welcome
        self.assertNotEqual(by["anna"]["screens"]["01"]["group"], by["anna"]["screens"]["02"]["group"])
        self.assertEqual(run["groups"][by["anna"]["screens"]["02"]["group"]]["title"], "Create your account")

    def test_typed_texts_never_reach_the_page(self):
        for p in dashboard.load_run(self.root)["personas"]:
            self.assertNotIn("S3cret-pass", json.dumps(p))

    def test_check_trace(self):
        trace = json.loads(next(self.root.rglob("trace.json")).read_text())
        self.assertEqual(dashboard.check_trace(trace), [])
        broken = json.loads(json.dumps(trace))
        broken["steps"][2]["id"] = broken["steps"][1]["id"]
        self.assertIn("two steps have the same id", dashboard.check_trace(broken))
        moved = json.loads(json.dumps(trace))
        moved["steps"].reverse()
        self.assertIn("the first step of a mobile trace must be launchApp", dashboard.check_trace(moved))
        self.assertEqual(dashboard.check_trace([]), ["the trace is not a JSON object"])

    def test_check_trace_handles_malformed_null_and_non_container_fields(self):
        malformed = {
            "schema": "ecr.trace/0",
            "adapter": None,
            "steps": [{"id": "s1", "action": None, "checkpoints": 1}],
        }
        problems = dashboard.check_trace(malformed)
        self.assertTrue(problems)
        self.assertIn("step s1 has no action", problems)

        mobile_null_action = {
            "schema": "ecr.trace/0",
            "adapter": {"id": "mobile-maestro"},
            "steps": [{"id": "s1", "action": None}],
        }
        problems = dashboard.check_trace(mobile_null_action)
        self.assertIn("step s1 has no action", problems)
        self.assertIn("the first step of a mobile trace must be launchApp", problems)

        bad_checkpoints = {
            "schema": "ecr.trace/0",
            "adapter": {"id": "mobile-maestro"},
            "steps": [{"id": "s1", "action": {"kind": "launchApp"}, "checkpoints": 1}],
        }
        problems = dashboard.check_trace(bad_checkpoints)
        self.assertTrue(problems)

    def test_the_map_maker_is_marked_and_finds_a_screen_no_persona_reached(self):
        run = dashboard.load_run(self.root)
        mapper = [p for p in run["personas"] if p["mapper"]]
        self.assertEqual([p["trace"]["persona"]["id"] for p in mapper], ["map"])
        groups = lambda ps: {s["group"] for p in ps for s in p["screens"].values()}
        others = [p for p in run["personas"] if not p["mapper"]]
        only_mapped = groups(mapper) - groups(others)
        self.assertEqual([run["groups"][g]["title"] for g in only_mapped], ["Help"])

    def test_two_runs_open_together_with_distinct_keys(self):
        other = dashboard_demo.write(Path(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, other, True)
        run = dashboard.load_run([self.root, other])
        keys = [p["key"] for p in run["personas"]]
        self.assertEqual(len(keys), 10)
        self.assertEqual(len(set(keys)), 10)
        self.assertTrue(all(k.startswith(("1:", "2:")) for k in keys))
        self.assertIn(other.resolve(), dashboard.locate([self.root, other], keys[-1]).parents)
        self.assertIsNone(dashboard.locate([self.root, other], "3:android-anna/results/anna"))
        self.assertIsNone(dashboard.locate([self.root, other], "1:../.."))
        bad = json.loads(json.dumps(trace))
        bad["steps"][1]["checkpoints"] = [{"id": "c", "check": {"kind": "looksNice", "target": {"text": "OK"}}}]
        self.assertIn("check c must say visible or notVisible, of a text or an id", dashboard.check_trace(bad))

    def test_the_map_maker_is_marked_and_finds_a_screen_no_persona_reached(self):
        run = dashboard.load_run(self.root)
        mapper = [p for p in run["personas"] if p["mapper"]]
        self.assertEqual([p["trace"]["persona"]["id"] for p in mapper], ["map"])
        groups = lambda ps: {s["group"] for p in ps for s in p["screens"].values()}
        others = [p for p in run["personas"] if not p["mapper"]]
        only_mapped = groups(mapper) - groups(others)
        self.assertEqual([run["groups"][g]["title"] for g in only_mapped], ["Help"])

    def test_two_runs_open_together_with_distinct_keys(self):
        other = dashboard_demo.write(Path(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, other, True)
        run = dashboard.load_run([self.root, other])
        keys = [p["key"] for p in run["personas"]]
        self.assertEqual(len(keys), 10)
        self.assertEqual(len(set(keys)), 10)
        self.assertTrue(all(k.startswith(("1:", "2:")) for k in keys))
        self.assertIn(other.resolve(), dashboard.locate([self.root, other], keys[-1]).parents)
        self.assertIsNone(dashboard.locate([self.root, other], "3:android-anna/results/anna"))
        self.assertIsNone(dashboard.locate([self.root, other], "1:../.."))


class CraftedScreenTree(unittest.TestCase):
    def test_a_doctype_or_entity_is_refused(self):
        folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, folder, True)
        good = '<hierarchy><node text="Save" bounds="[0,0][10,10]" clickable="true"/></hierarchy>'
        (folder / "01.xml").write_text(good)
        self.assertEqual(dashboard.screen_elements(folder / "01.xml")[0]["label"], "Save")
        crafted = '<!DOCTYPE h [<!ENTITY x "EXPANDED">]><hierarchy><node text="&x;" bounds="[0,0][10,10]"/></hierarchy>'
        (folder / "02.xml").write_text(crafted)
        self.assertEqual(dashboard.screen_elements(folder / "02.xml"), [])
        self.assertEqual(dashboard.screen_layout(folder / "02.xml"), [])

    def test_deeply_nested_screen_tree_does_not_hit_recursion_limit(self):
        folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, folder, True)
        depth = 1200
        deep = (
            "<hierarchy>"
            + '<node class="android.widget.FrameLayout">' * depth
            + '<node class="android.widget.TextView" text="Leaf" clickable="true"/>'
            + "</node>" * depth
            + "</hierarchy>"
        )
        (folder / "deep.xml").write_text(deep, encoding="utf-8")
        layout = dashboard.screen_layout(folder / "deep.xml")
        self.assertEqual(len(layout), depth + 1)
        self.assertEqual(layout[0], "0FrameLayout")
        self.assertEqual(layout[-1], f"{depth}TextViewcn")

    def test_screen_layout_preserves_document_order_and_skips_systemui(self):
        folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, folder, True)
        tree = (
            "<hierarchy>"
            '<node class="android.widget.LinearLayout">'
            '<node class="android.widget.Button" text="First" clickable="true"/>'
            '<node class="android.view.View" package="com.android.systemui">'
            '<node class="android.widget.TextView" text="Status"/>'
            "</node>"
            '<node class="android.widget.TextView" content-desc="Second"/>'
            "</node>"
            '<node class="android.widget.CheckBox" checkable="true"/>'
            "</hierarchy>"
        )
        (folder / "order.xml").write_text(tree, encoding="utf-8")
        self.assertEqual(
            dashboard.screen_layout(folder / "order.xml"),
            ["0LinearLayout", "1Buttoncn", "1TextViewn", "0CheckBoxc"],
        )


class Export(unittest.TestCase):
    def test_the_static_demo_has_the_page_the_run_and_every_screen(self):
        out = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, out, True)
        root = dashboard_demo.write(out / "run")
        dashboard.export(root, out / "site")
        run = json.loads((out / "site" / "api" / "run").read_text())
        self.assertTrue(run["static"])
        for name in ("index.html", "app.js", "style.css", "api/run.json"):
            self.assertTrue((out / "site" / name).exists(), name)
        for p in run["personas"]:
            for screen in p["screens"].values():
                self.assertTrue((out / "site" / screen["url"]).is_file())
        self.assertNotIn(str(root), json.dumps(run))   # no local path in a public file

    def test_a_real_run_is_never_exported(self):
        with self.assertRaises(SystemExit):
            dashboard.main(["runs/x", "--export", "site"])

    def test_export_skips_symlinked_screens_and_metadata(self):
        out = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, out, True)
        root = dashboard_demo.write(out / "run")
        outside = out / "outside-secret.txt"
        outside.write_text("OUTSIDE-SECRET", encoding="utf-8")
        anna = root / "android-anna" / "results" / "anna"
        params = anna / "trace.params.json"
        params.write_text('{"TEXT_1": "S3cret-pass"}', encoding="utf-8")
        (anna / "99.svg").symlink_to(params)
        (anna / "98.png").symlink_to(outside)
        findings = anna / "findings.json"
        if findings.exists():
            findings.unlink()
        findings.symlink_to(params)
        dashboard.export(root, out / "site")
        exported_run = (out / "site" / "api" / "run").read_text(encoding="utf-8")
        self.assertNotIn("S3cret-pass", exported_run)
        self.assertNotIn("OUTSIDE-SECRET", exported_run)
        copied = [p.name for p in (out / "site" / "screens").rglob("*")]
        self.assertNotIn("99.svg", copied)
        self.assertNotIn("98.png", copied)


class Server(unittest.TestCase):
    def setUp(self):
        self.root = dashboard_demo.write(Path(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, self.root, True)
        self.anna = self.root / "android-anna" / "results" / "anna"
        (self.anna / "trace.params.json").write_text('{"TEXT_1": "S3cret-pass"}')
        self.app = dashboard.App(self.root)
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), dashboard.make_handler(self.app))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.base = f"http://127.0.0.1:{self.server.server_port}"

    def get(self, path, token=True, headers=None):
        req = urllib.request.Request(self.base + path, headers={**({"X-Dashboard-Token": self.app.token} if token else {}), **(headers or {})})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def post(self, path, body, header=True, token=True, headers=None):
        req = urllib.request.Request(self.base + path, data=json.dumps(body).encode(), method="POST",
                                     headers={"Content-Type": "application/json", **({"X-Dashboard": "1"} if header else {}),
                                              **({"X-Dashboard-Token": self.app.token} if token else {}), **(headers or {})})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def test_the_page_and_the_run(self):
        self.assertEqual(self.get("/")[0], 200)
        self.assertEqual(self.get("/app.js")[0], 200)
        code, body = self.get("/api/run")
        self.assertEqual(code, 200)
        self.assertEqual(len(json.loads(body)["personas"]), 5)
        self.assertNotIn(b"S3cret-pass", body)

    def test_other_sites_and_a_missing_token_are_refused(self):
        key = "android-anna/results/anna"
        port = self.server.server_port
        rebound = {"Host": f"attacker.example:{port}"}   # DNS rebinding: the browser sends the site's own name
        self.assertEqual(self.get("/api/run", headers=rebound)[0], 421)
        self.assertEqual(self.get("/", headers=rebound)[0], 421)
        self.assertEqual(self.post(f"/api/notes?persona={key}", {"screens": {}}, headers=rebound)[0], 421)
        self.assertEqual(self.get("/api/run", headers={"Host": f"localhost:{port}"})[0], 200)
        self.assertEqual(self.get("/api/run", token=False)[0], 403)
        self.assertEqual(self.get("/api/run", token=False, headers={"X-Dashboard-Token": "guess"})[0], 403)
        self.assertEqual(self.get(f"/api/run?t={self.app.token}", token=False)[0], 200)   # an <img> gives it in the URL
        self.assertEqual(self.get(f"/api/screen?persona={key}&name=01.svg", token=False)[0], 403)
        self.assertEqual(self.get("/", token=False)[0], 200)   # the page itself holds no result
        self.assertEqual(self.post(f"/api/notes?persona={key}", {"screens": {}}, token=False)[0], 403)
        self.assertEqual(self.post(f"/api/notes?persona={key}", {"screens": {}}, headers={"Origin": "http://attacker.example"})[0], 403)
        self.assertFalse((self.anna / "trace.notes.json").exists())

    def test_a_screenshot_never_runs_as_a_page(self):
        key = "android-anna/results/anna"
        req = urllib.request.Request(f"{self.base}/api/screen?persona={key}&name=01.svg", headers={"X-Dashboard-Token": self.app.token})
        with urllib.request.urlopen(req) as r:
            self.assertIn("sandbox", r.headers["Content-Security-Policy"])
            self.assertIn("default-src 'none'", r.headers["Content-Security-Policy"])
        with urllib.request.urlopen(self.base + "/") as r:
            self.assertIn("script-src 'self'", r.headers["Content-Security-Policy"])

    def test_only_screenshots_are_served(self):
        key = "android-anna/results/anna"
        self.assertEqual(self.get(f"/api/screen?persona={key}&name=01.svg")[0], 200)
        for name in ("trace.params.json", "trace.json", "../../../anna/01.svg", "report.md"):
            self.assertEqual(self.get(f"/api/screen?persona={key}&name={name}")[0], 404, name)
        self.assertEqual(self.get("/api/screen?persona=../../etc&name=01.png")[0], 404)
        self.assertEqual(self.get("/trace.params.json")[0], 404)

    def test_notes_and_the_guard_against_other_sites(self):
        key = "android-anna/results/anna"
        notes = {"steps": {"s2": [{"id": "c1", "text": "Too small", "at": "2026-11-25T12:00:00Z", "resolved": False}]}, "trace": []}
        self.assertEqual(self.post(f"/api/notes?persona={key}", notes, header=False)[0], 403)
        self.assertFalse((self.anna / "trace.notes.json").exists())
        self.assertEqual(self.post(f"/api/notes?persona={key}", notes)[0], 200)
        saved = json.loads((self.anna / "trace.notes.json").read_text())
        self.assertEqual(saved["schema"], dashboard.NOTES_SCHEMA)
        self.assertEqual(saved["steps"]["s2"][0]["text"], "Too small")
        notes["screens"] = {"03": [{"id": "c2", "text": "Empty list says nothing", "at": "2026-11-25T12:00:00Z", "resolved": False}]}
        self.assertEqual(self.post(f"/api/notes?persona={key}", notes)[0], 200)
        saved = json.loads((self.anna / "trace.notes.json").read_text())
        self.assertEqual(saved["screens"]["03"][0]["text"], "Empty list says nothing")
        self.assertEqual(self.post("/api/notes?persona=../../..", notes)[0], 404)

    def test_a_check_is_saved_and_the_explored_trace_kept_once(self):
        key = "android-anna/results/anna"
        explored = json.loads((self.anna / "trace.json").read_text())
        edited = json.loads(json.dumps(explored))
        edited["steps"][2].setdefault("checkpoints", []).append(
            {"id": "s3-check1", "check": {"kind": "notVisible", "target": {"text": "Save"}}, "observed": "failed"})
        self.assertEqual(self.post(f"/api/trace?persona={key}", edited), (200, {"ok": True, "checkedByEcr": False}))
        self.assertEqual(json.loads((self.anna / "trace.json").read_text()), edited)
        self.assertEqual(json.loads((self.anna / "trace.explored.json").read_text()), explored)
        edited["steps"][2]["checkpoints"][-1]["observed"] = "held"
        self.assertEqual(self.post(f"/api/trace?persona={key}", edited)[0], 200)
        self.assertEqual(json.loads((self.anna / "trace.explored.json").read_text()), explored)   # still the explored one

    def test_only_checks_can_change(self):
        key = "android-anna/results/anna"
        before = (self.anna / "trace.json").read_text()
        moved = json.loads(before)
        moved["steps"][1]["intent"] = "Something else"
        code, body = self.post(f"/api/trace?persona={key}", moved)
        self.assertEqual(code, 422)
        self.assertIn("only checks can change: the steps must stay as explored", body["problems"])
        self.assertEqual(self.post(f"/api/trace?persona={key}", {"schema": "ecr.trace/0", "steps": []})[0], 422)
        self.assertEqual(self.post(f"/api/compile?persona={key}", json.loads(before))[0], 404)
        self.assertEqual((self.anna / "trace.json").read_text(), before)

    def test_save_returns_422_on_malformed_trace_and_null_steps_in_existing_trace(self):
        key = "android-anna/results/anna"
        malformed = {
            "schema": "ecr.trace/0",
            "adapter": None,
            "steps": [{"id": "s1", "action": None, "checkpoints": 1}],
        }
        code, body = self.post(f"/api/trace?persona={key}", malformed)
        self.assertEqual(code, 422)
        self.assertFalse(body["ok"])
        self.assertTrue(body["problems"])

        valid = json.loads((self.anna / "trace.json").read_text(encoding="utf-8"))
        (self.anna / "trace.explored.json").write_text(
            json.dumps({"schema": "ecr.trace/0", "steps": None}),
            encoding="utf-8",
        )
        code, body = self.post(f"/api/trace?persona={key}", valid)
        self.assertEqual(code, 422)
        self.assertIn("only checks can change: the steps must stay as explored", body["problems"])

    def test_symlinks_are_never_served_loaded_or_followed_on_save(self):
        key = "android-anna/results/anna"
        outside_dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, outside_dir, True)
        outside = outside_dir / "secret.png"
        outside.write_bytes(b"OUTSIDE-SECRET")
        outside_sal = outside_dir / "saliency.json"
        outside_sal.write_text('{"points": [[0.5, 0.5, 1.0]]}', encoding="utf-8")
        params = self.anna / "trace.params.json"
        (self.anna / "99.svg").symlink_to(params)
        (self.anna / "98.png").symlink_to(outside)
        (self.anna / "01.saliency.json").symlink_to(outside_sal)
        findings = self.anna / "findings.json"
        if findings.exists():
            findings.unlink()
        findings.symlink_to(params)
        (self.anna / "trace.notes.json").symlink_to(params)
        linked_dir = self.root / "android-linked" / "results" / "linked"
        linked_dir.mkdir(parents=True)
        (linked_dir / "trace.json").symlink_to(self.anna / "trace.json")

        self.assertEqual(self.get(f"/api/screen?persona={key}&name=99.svg")[0], 404)
        self.assertEqual(self.get(f"/api/screen?persona={key}&name=98.png")[0], 404)
        self.assertIsNone(self.app.folder("android-linked/results/linked"))
        code, body = self.get("/api/run")
        self.assertEqual(code, 200)
        self.assertNotIn(b"S3cret-pass", body)
        self.assertNotIn(b"OUTSIDE-SECRET", body)
        run = json.loads(body)
        self.assertNotIn("android-linked/results/linked", [p["key"] for p in run["personas"]])
        anna_data = next(p for p in run["personas"] if p["key"] == key)
        self.assertNotIn("99", anna_data["screens"])
        self.assertNotIn("98", anna_data["screens"])
        self.assertNotIn("saliency", anna_data["screens"]["01"])
        self.assertIsNone(anna_data["findings"])

        victim = outside_dir / "victim.json"
        (self.anna / "trace.explored.json").symlink_to(victim)
        edited = json.loads((self.anna / "trace.json").read_text(encoding="utf-8"))
        edited["steps"][2].setdefault("checkpoints", []).append(
            {"id": "s3-sym", "check": {"kind": "visible", "target": {"text": "Save"}}, "observed": "held"})
        code, _ = self.post(f"/api/trace?persona={key}", edited)
        self.assertEqual(code, 200)
        self.assertFalse(victim.exists())

    def test_notes_post_does_not_overwrite_preplanted_tmp_sentinel(self):
        key = "android-anna/results/anna"
        sentinel = self.anna / ".trace.notes.json.tmp"
        sentinel.write_text("SENTINEL-DO-NOT-OVERWRITE", encoding="utf-8")
        notes = {"screens": {"01": [{"id": "c1", "text": "Check", "at": "2026-11-25T12:00:00Z", "resolved": False}]}, "steps": {}}
        self.assertEqual(self.post(f"/api/notes?persona={key}", notes)[0], 200)
        self.assertEqual(sentinel.read_text(encoding="utf-8"), "SENTINEL-DO-NOT-OVERWRITE")
        saved = json.loads((self.anna / "trace.notes.json").read_text(encoding="utf-8"))
        self.assertEqual(saved["screens"]["01"][0]["text"], "Check")


class WriteAtomic(unittest.TestCase):
    def setUp(self):
        self.folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.folder, True)

    def test_preplanted_predictable_tmp_file_is_not_overwritten_and_uses_unique_temp_file(self):
        target = self.folder / "trace.notes.json"
        predictable = self.folder / ".trace.notes.json.tmp"
        predictable.write_text("SENTINEL-DO-NOT-OVERWRITE", encoding="utf-8")

        replaced = []
        real_replace = dashboard.os.replace

        def record_replace(src, dst):
            replaced.append((Path(src), Path(dst)))
            return real_replace(src, dst)

        with mock.patch.object(dashboard.tempfile, "NamedTemporaryFile", wraps=tempfile.NamedTemporaryFile) as ntf, \
                mock.patch.object(dashboard.os, "replace", side_effect=record_replace):
            dashboard.write_atomic(target, {"ok": True})

        self.assertEqual(json.loads(target.read_text(encoding="utf-8")), {"ok": True})
        self.assertEqual(predictable.read_text(encoding="utf-8"), "SENTINEL-DO-NOT-OVERWRITE")
        ntf.assert_called_once()
        _, kwargs = ntf.call_args
        self.assertEqual(kwargs.get("dir"), self.folder)
        self.assertEqual(kwargs.get("prefix"), ".trace.notes.json.")
        self.assertEqual(kwargs.get("suffix"), ".tmp")
        self.assertIs(kwargs.get("delete"), False)
        self.assertEqual(len(replaced), 1)
        src, dst = replaced[0]
        self.assertEqual(dst, target)
        self.assertEqual(src.parent, self.folder)
        self.assertNotEqual(src, predictable)

    def test_preplanted_predictable_tmp_symlink_does_not_overwrite_outside_target(self):
        outside_dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, outside_dir, True)
        victim = outside_dir / "victim.txt"
        victim.write_text("ORIGINAL-OUTSIDE", encoding="utf-8")
        predictable = self.folder / ".trace.notes.json.tmp"
        try:
            predictable.symlink_to(victim)
        except OSError as exc:
            self.skipTest(f"symlinks unavailable: {exc}")

        target = self.folder / "trace.notes.json"
        dashboard.write_atomic(target, {"ok": True})
        self.assertEqual(victim.read_text(encoding="utf-8"), "ORIGINAL-OUTSIDE")
        self.assertEqual(json.loads(target.read_text(encoding="utf-8")), {"ok": True})

    def test_cleanup_removes_temp_file_on_replace_failure(self):
        target = self.folder / "trace.notes.json"
        with mock.patch.object(dashboard.os, "replace", side_effect=OSError("simulated failure")):
            with self.assertRaises(OSError):
                dashboard.write_atomic(target, {"ok": True})
        self.assertFalse(target.exists())
        self.assertEqual(list(self.folder.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
