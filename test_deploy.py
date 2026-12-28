import ast
import io
import os
import signal
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import deploy  # noqa: E402


def run(*args):
    return subprocess.run([sys.executable, str(HERE / "deploy.py"), *args], capture_output=True, text=True)


class DeployTest(unittest.TestCase):
    def test_axiom_fast_prints_site_and_booking(self):
        r = run("axiom", "--fast")
        self.assertEqual(r.returncode, 0)
        self.assertIn("https://deployaxiom.com", r.stdout)
        self.assertIn("https://calendar.app.google/rD42RF3YVLaRV52J6", r.stdout)
        self.assertTrue(r.stdout.startswith("$ deploy axiom\n"))

    def test_no_argument_shows_usage(self):
        r = run()
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout.strip(), deploy.USAGE)

    def test_other_word_refuses_politely(self):
        r = run("pizza")
        self.assertEqual(r.returncode, 2)
        self.assertIn("Only axiom deploys here.", r.stdout)
        self.assertIn(deploy.USAGE, r.stdout)

    def test_piped_output_has_no_color_codes(self):
        r = run("axiom", "--fast")
        self.assertNotIn("\033[", r.stdout)

    def test_no_prices_or_network(self):
        src = (HERE / "deploy.py").read_text()
        for bad in ("$1", "$2", "$3", "$4", "$5", "$6", "$7", "$8", "$9", "urllib", "socket", "http.client", "requests"):
            self.assertNotIn(bad, src)
        buf = io.StringIO()
        self.assertEqual(deploy.deploy(fast=True, out=buf), 0)

    def test_imports_stay_local(self):
        tree = ast.parse((HERE / "deploy.py").read_text())
        names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names |= {a.name for a in node.names}
            elif isinstance(node, ast.ImportFrom):
                names.add(node.module)
            elif isinstance(node, ast.Name):
                self.assertNotIn(node.id, ("__import__", "eval", "exec", "open"))
            elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "os":
                self.assertIn(node.attr, ("environ", "open", "dup2", "devnull", "O_WRONLY"))
        self.assertEqual(names, {"os", "sys", "time"})

    def test_readme_shows_what_it_prints(self):
        readme = (HERE / "README.md").read_text(encoding="utf-8")
        shown = readme.split("What it prints:\n\n```\n", 1)[1].split("```", 1)[0]
        self.assertEqual(run("axiom", "--fast").stdout, shown)

    def test_fast_is_what_skips_the_pauses(self):
        for fast, slept in ((True, False), (False, True)):
            with mock.patch("time.sleep") as sleep:
                deploy.deploy(fast=fast, out=io.StringIO())
            self.assertEqual(sleep.called, slept, fast)

    def test_color_only_on_a_willing_terminal(self):
        class Tty(io.StringIO):
            def isatty(self):
                return True

        for env, colored in (({"TERM": "xterm"}, True), ({"NO_COLOR": "1"}, False), ({"TERM": "dumb"}, False)):
            out = Tty()
            with mock.patch.dict(os.environ, env, clear=True):
                deploy.deploy(fast=True, out=out)
            self.assertEqual("\033[" in out.getvalue(), colored, env)

    def test_ctrl_c_exits_quietly(self):
        with mock.patch.object(deploy, "main", side_effect=KeyboardInterrupt):
            self.assertEqual(deploy.cli(), 130)

    @unittest.skipUnless(hasattr(signal, "SIGPIPE"), "POSIX pipes")
    def test_closed_pipe_leaves_no_traceback(self):
        for args in (["axiom", "--fast"], ["--fast"], ["other"]):
            p = subprocess.Popen([sys.executable, str(HERE / "deploy.py"), *args],
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            p.stdout.close()  # the reader is gone before the first line is written
            err = p.stderr.read()
            p.stderr.close()
            self.assertEqual((p.wait(timeout=30), err), (1, b""), args)


if __name__ == "__main__":
    unittest.main()
