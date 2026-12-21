"""The private results path, end to end and offline: encrypt_results.sh on the runner,
then collect.sh on your machine (with a stand-in for the GitHub CLI)."""
import io
import json
import os
import shutil
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAKE_GH = """#!/usr/bin/env bash
# Stands in for the GitHub CLI: the run's artifacts are already in $FAKE_ARTIFACTS
case "$1 $2" in
  "repo view") echo "someone/app" ;;
  "api repos/someone/app/actions/runs/123/artifacts") ls "$FAKE_ARTIFACTS" ;;
  "run download") mkdir -p "$7" && cp -R "$FAKE_ARTIFACTS/$5"/. "$7"/ ;;   # run download <run> -n <artifact> -D <dir>
  *) echo "unexpected gh call: $*" >&2; exit 1 ;;
esac
"""
REPORT = "Settings: the device name is cut to 'Secret C...'\n"


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, check=True, **kw)


def new_key(path):
    run(["openssl", "genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048", "-out", str(path)])
    return path


@unittest.skipUnless(shutil.which("openssl") and shutil.which("bash"), "needs openssl and bash")
class ResultsPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.key = new_key(cls.tmp / "private.pem")
        # The runner: a checkout with the public key and one persona's results
        cls.runner = cls.tmp / "runner"
        (cls.runner / "results" / "noah").mkdir(parents=True)
        run(["openssl", "pkey", "-in", str(cls.key), "-pubout", "-out", str(cls.runner / "results_public.pem")])
        (cls.runner / "results/noah/report.md").write_text(REPORT, encoding="utf-8")
        (cls.runner / "results/noah/findings.json").write_text(json.dumps(
            {"score": 6, "issues": [{"title": "Device name cut", "severity": "minor", "screen": "Settings"}]}))
        cls.encrypt = run(["bash", str(ROOT / "scripts/encrypt_results.sh"), "noah"], cwd=cls.runner)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def test_runner_uploads_only_ciphertext(self):
        enc = self.runner / "results.enc"
        self.assertEqual(sorted(p.name for p in enc.iterdir()), ["noah.key.bin", "noah.tgz.enc"])
        self.assertFalse((self.runner / "results.tgz").exists())
        self.assertNotIn(b"Secret C", (enc / "noah.tgz.enc").read_bytes())
        # The AES key is only printed inside a mask command, which GitHub hides from the log
        self.assertTrue(all(line.startswith("::add-mask::") for line in self.encrypt.stdout.splitlines()))

    def test_collect_decrypts_and_writes_the_summary(self):
        shutil.copytree(self.runner / "results.enc", self.tmp / "artifacts" / "results-noah")
        bin_dir = self.tmp / "bin"
        bin_dir.mkdir()
        (bin_dir / "gh").write_text(FAKE_GH)
        (bin_dir / "gh").chmod(0o755)
        env = dict(os.environ, PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
                   FAKE_ARTIFACTS=str(self.tmp / "artifacts"), SUMMARY_GROUPING="0")
        out = self.tmp / "run"
        res = subprocess.run(["bash", str(ROOT / "scripts/collect.sh"), "123", str(self.key), str(out)],
                             cwd=self.tmp, env=env, capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertEqual((out / "noah/results/noah/report.md").read_text(encoding="utf-8"), REPORT)
        self.assertIn("| minor | Device name cut | 1 (noah) | Settings |",
                      (out / "SUMMARY.md").read_text(encoding="utf-8"))

    def collect_custom_archive(self, build_tar):
        with tempfile.TemporaryDirectory() as work:
            work_path = Path(work)
            tgz = work_path / "bad.tgz"
            with tarfile.open(tgz, "w:gz") as tf:
                build_tar(tf)
            art = work_path / "artifacts" / "results-bad"
            art.mkdir(parents=True)
            aes_key = run(["openssl", "rand", "-hex", "32"]).stdout.strip()
            run(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-salt",
                 "-in", str(tgz), "-out", str(art / "bad.tgz.enc"), "-pass", f"pass:{aes_key}"])
            subprocess.run(
                ["openssl", "pkeyutl", "-encrypt", "-pubin", "-inkey",
                 str(self.runner / "results_public.pem"), "-pkeyopt", "rsa_padding_mode:oaep",
                 "-out", str(art / "bad.key.bin")],
                input=aes_key.encode("ascii"), check=True, capture_output=True,
            )
            bin_dir = work_path / "bin"
            bin_dir.mkdir()
            (bin_dir / "gh").write_text(FAKE_GH)
            (bin_dir / "gh").chmod(0o755)
            env = dict(os.environ, PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
                       FAKE_ARTIFACTS=str(work_path / "artifacts"), SUMMARY_GROUPING="0")
            out = work_path / "run"
            res = subprocess.run(
                ["bash", str(ROOT / "scripts/collect.sh"), "123", str(self.key), str(out)],
                cwd=work_path, env=env, capture_output=True, text=True,
            )
            extracted = sorted(p.relative_to(out / "bad").as_posix() for p in (out / "bad").rglob("*")) if (out / "bad").exists() else []
            leftover_tgz = (out / "enc" / "results-bad" / "bad.tgz").exists()
            return res, extracted, leftover_tgz

    def test_collect_refuses_hardlink_member(self):
        def build(tf):
            data = b"ok\n"
            reg = tarfile.TarInfo("results/bad/report.md")
            reg.size = len(data)
            tf.addfile(reg, io.BytesIO(data))
            link = tarfile.TarInfo("results/bad/hard")
            link.type = tarfile.LNKTYPE
            link.linkname = "results/bad/report.md"
            tf.addfile(link)

        res, extracted, leftover_tgz = self.collect_custom_archive(build)
        self.assertNotEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertEqual(extracted, [])
        self.assertFalse(leftover_tgz)

    def test_collect_refuses_special_file_member(self):
        def build(tf):
            fifo = tarfile.TarInfo("results/bad/pipe")
            fifo.type = tarfile.FIFOTYPE
            tf.addfile(fifo)

        res, extracted, leftover_tgz = self.collect_custom_archive(build)
        self.assertNotEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertEqual(extracted, [])
        self.assertFalse(leftover_tgz)

    def test_collect_refuses_symlink_member(self):
        def build(tf):
            sym = tarfile.TarInfo("results/bad/sym")
            sym.type = tarfile.SYMTYPE
            sym.linkname = "/etc/passwd"
            tf.addfile(sym)

        res, extracted, leftover_tgz = self.collect_custom_archive(build)
        self.assertNotEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertEqual(extracted, [])
        self.assertFalse(leftover_tgz)

    def test_collect_refuses_backslash_and_drive_traversal(self):
        for bad_name in ("results\\..\\outside.txt", "C:/outside.txt", "../outside.txt"):
            with self.subTest(member=bad_name):
                def build(tf, member=bad_name):
                    data = b"x\n"
                    reg = tarfile.TarInfo(member)
                    reg.size = len(data)
                    tf.addfile(reg, io.BytesIO(data))

                res, extracted, leftover_tgz = self.collect_custom_archive(build)
                self.assertNotEqual(res.returncode, 0, res.stdout + res.stderr)
                self.assertEqual(extracted, [])
                self.assertFalse(leftover_tgz)

    def test_another_key_cannot_open_it(self):
        other = new_key(self.tmp / "other.pem")
        res = subprocess.run(["openssl", "pkeyutl", "-decrypt", "-inkey", str(other), "-pkeyopt",
                              "rsa_padding_mode:oaep", "-in", str(self.runner / "results.enc/noah.key.bin")],
                             capture_output=True)
        self.assertNotEqual(res.returncode, 0)

    def test_aes_key_never_passed_on_openssl_command_line(self):
        real_openssl = shutil.which("openssl")
        with tempfile.TemporaryDirectory() as work:
            work_path = Path(work)
            bin_dir, runner = work_path / "bin", work_path / "runner"
            bin_dir.mkdir()
            (runner / "results" / "noah").mkdir(parents=True)
            shutil.copy(self.runner / "results_public.pem", runner / "results_public.pem")
            (runner / "results/noah/report.md").write_text(REPORT, encoding="utf-8")
            (runner / "results/noah/findings.json").write_text(json.dumps({"score": 7, "issues": []}), encoding="utf-8")

            args_log = work_path / "openssl-args.log"
            wrapper = (
                "#!/usr/bin/env bash\n"
                "printf '%s\\n' \"$*\" >> \"$OPENSSL_ARGS_LOG\"\n"
                f"exec \"{real_openssl}\" \"$@\"\n"
            )
            (bin_dir / "openssl").write_text(wrapper, encoding="utf-8")
            (bin_dir / "openssl").chmod(0o755)
            (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8")
            (bin_dir / "gh").chmod(0o755)

            env = dict(
                os.environ,
                PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
                OPENSSL_ARGS_LOG=str(args_log),
                FAKE_ARTIFACTS=str(work_path / "artifacts"),
                SUMMARY_GROUPING="0",
            )
            enc = subprocess.run(["bash", str(ROOT / "scripts/encrypt_results.sh"), "noah"],
                                 cwd=runner, env=env, capture_output=True, text=True)
            self.assertEqual(enc.returncode, 0, enc.stdout + enc.stderr)
            aes_key = next(
                line.split("::add-mask::", 1)[1]
                for line in enc.stdout.splitlines()
                if line.startswith("::add-mask::")
            )

            shutil.copytree(runner / "results.enc", work_path / "artifacts" / "results-noah")
            out = work_path / "run"
            col = subprocess.run(["bash", str(ROOT / "scripts/collect.sh"), "123", str(self.key), str(out)],
                                 cwd=work_path, env=env, capture_output=True, text=True)
            self.assertEqual(col.returncode, 0, col.stdout + col.stderr)
            self.assertEqual((out / "noah/results/noah/report.md").read_text(encoding="utf-8"), REPORT)

            logged = args_log.read_text(encoding="utf-8")
            self.assertNotIn("pass:", logged)
            self.assertNotIn(aes_key, logged)
            self.assertEqual(logged.count("-pass stdin"), 2)

    def test_collect_refuses_artifact_name_traversal_and_glob(self):
        for bad_art in ("results-../../escaped", "results-*", "results-foo bar"):
            with self.subTest(artifact=bad_art):
                with tempfile.TemporaryDirectory() as work:
                    work_path = Path(work)
                    bin_dir = work_path / "bin"
                    bin_dir.mkdir()
                    download_log = work_path / "downloads.log"
                    (bin_dir / "gh").write_text(
                        "#!/usr/bin/env bash\n"
                        'case "$1 $2" in\n'
                        '  "repo view") echo "someone/app" ;;\n'
                        '  "api repos/someone/app/actions/runs/123/artifacts") printf \'%s\\n\' "$BAD_ARTIFACT" ;;\n'
                        '  "run download") printf \'%s\\n\' "$*" >> "$DOWNLOAD_LOG"; mkdir -p "$7" ;;\n'
                        '  *) exit 1 ;;\n'
                        "esac\n",
                        encoding="utf-8",
                    )
                    (bin_dir / "gh").chmod(0o755)
                    env = dict(
                        os.environ,
                        PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
                        BAD_ARTIFACT=bad_art,
                        DOWNLOAD_LOG=str(download_log),
                        SUMMARY_GROUPING="0",
                    )
                    out = work_path / "nested" / "run"
                    res = subprocess.run(
                        ["bash", str(ROOT / "scripts/collect.sh"), "123", str(self.key), str(out)],
                        cwd=work_path, env=env, capture_output=True, text=True,
                    )
                    self.assertNotEqual(res.returncode, 0, res.stdout + res.stderr)
                    self.assertFalse(download_log.exists(), "gh run download should not run for unsafe artifact names")
                    self.assertFalse((work_path / "nested" / "escaped").exists())

    def test_collect_refuses_reserved_and_unsafe_result_names(self):
        for bad_name in ("enc", "-flag", "bad name"):
            with self.subTest(name=bad_name):
                with tempfile.TemporaryDirectory() as work:
                    work_path = Path(work)
                    art = work_path / "artifacts" / "results-bad"
                    art.mkdir(parents=True)
                    shutil.copy(self.runner / "results.enc" / "noah.key.bin", art / f"{bad_name}.key.bin")
                    shutil.copy(self.runner / "results.enc" / "noah.tgz.enc", art / f"{bad_name}.tgz.enc")
                    bin_dir = work_path / "bin"
                    bin_dir.mkdir()
                    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8")
                    (bin_dir / "gh").chmod(0o755)
                    env = dict(
                        os.environ,
                        PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
                        FAKE_ARTIFACTS=str(work_path / "artifacts"),
                        SUMMARY_GROUPING="0",
                    )
                    out = work_path / "run"
                    res = subprocess.run(
                        ["bash", str(ROOT / "scripts/collect.sh"), "123", str(self.key), str(out)],
                        cwd=work_path, env=env, capture_output=True, text=True,
                    )
                    self.assertNotEqual(res.returncode, 0, res.stdout + res.stderr)
                    self.assertFalse((out / "enc" / "results").exists())
                    self.assertFalse((out / bad_name / "results").exists())

    def test_collect_refuses_symlink_key_or_archive(self):
        for link_kind in ("key", "archive"):
            with self.subTest(link_kind=link_kind):
                with tempfile.TemporaryDirectory() as work:
                    work_path = Path(work)
                    art = work_path / "artifacts" / "results-noah"
                    art.mkdir(parents=True)
                    real_key = self.runner / "results.enc" / "noah.key.bin"
                    real_enc = self.runner / "results.enc" / "noah.tgz.enc"
                    if link_kind == "key":
                        os.symlink(real_key, art / "noah.key.bin")
                        shutil.copy(real_enc, art / "noah.tgz.enc")
                    else:
                        shutil.copy(real_key, art / "noah.key.bin")
                        os.symlink(real_enc, art / "noah.tgz.enc")
                    bin_dir = work_path / "bin"
                    bin_dir.mkdir()
                    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8")
                    (bin_dir / "gh").chmod(0o755)
                    env = dict(
                        os.environ,
                        PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
                        FAKE_ARTIFACTS=str(work_path / "artifacts"),
                        SUMMARY_GROUPING="0",
                    )
                    out = work_path / "run"
                    res = subprocess.run(
                        ["bash", str(ROOT / "scripts/collect.sh"), "123", str(self.key), str(out)],
                        cwd=work_path, env=env, capture_output=True, text=True,
                    )
                    self.assertNotEqual(res.returncode, 0, res.stdout + res.stderr)
                    self.assertFalse((out / "noah" / "results").exists())

    def test_collect_refuses_symlink_output_directory(self):
        with tempfile.TemporaryDirectory() as work:
            work_path = Path(work)
            shutil.copytree(self.runner / "results.enc", work_path / "artifacts" / "results-noah")
            bin_dir = work_path / "bin"
            bin_dir.mkdir()
            (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8")
            (bin_dir / "gh").chmod(0o755)
            outside = work_path / "outside"
            outside.mkdir()
            out = work_path / "run"
            out.mkdir()
            os.symlink(outside, out / "noah")
            env = dict(
                os.environ,
                PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
                FAKE_ARTIFACTS=str(work_path / "artifacts"),
                SUMMARY_GROUPING="0",
            )
            res = subprocess.run(
                ["bash", str(ROOT / "scripts/collect.sh"), "123", str(self.key), str(out)],
                cwd=work_path, env=env, capture_output=True, text=True,
            )
            self.assertNotEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertEqual(list(outside.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
