"""Check the two no-argument exporters without reading any studies."""
from pathlib import Path
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase

from build import ROOT


class BuildArguments(TestCase):
    def test_reject_before_input_and_output(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for script in ("build.py", "research_build.py"):
                copyfile(ROOT / script, root / script)
            for script, folder in (("build.py", "fixtures"), ("research_build.py", "research")):
                output = root / folder / "knowledge.json"
                output.parent.mkdir()
                for extra in ("{}", "--help", '{"measurement":"qualified"}'):
                    with self.subTest(script=script, extra=extra):
                        result = subprocess.run([sys.executable, "-B", script, extra],
                                                cwd=root, capture_output=True, timeout=30)
                        self.assertEqual(result.returncode, 1)
                        self.assertEqual(result.stdout, b"")
                        self.assertEqual(result.stderr.decode().strip(), script + " takes no arguments")
                        if extra == "{}":
                            self.assertFalse(output.exists())
                            output.write_bytes(b"keep")
                        else:
                            self.assertEqual(output.read_bytes(), b"keep")
