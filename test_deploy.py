import io
import subprocess
import sys
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
