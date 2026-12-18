""" Tests for the docs-search-mcp command line """

import subprocess
import sys
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path

from docs_search_mcp.cli import build_parser, main


class ParserTests(unittest.TestCase):
    def assert_refused(self, argv: list[str]) -> None:
        """ Check that argparse refuses argv with exit code 2 """
        # argparse prints its error to stderr and then raises SystemExit.
        # Hiding stderr keeps the test output clean.
        with redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as caught:
                build_parser().parse_args(argv)
        self.assertEqual(caught.exception.code, 2)

    def test_index_reads_its_folders_and_defaults_to_auto(self):
        arguments = build_parser().parse_args(["index", "--input", "docs", "--index", "out"])
        self.assertEqual(arguments.part, "index")
        self.assertEqual(arguments.input, Path("docs"))
        self.assertEqual(arguments.index, Path("out"))
        self.assertEqual(arguments.device, "auto")

    def test_serve_accepts_cpu(self):
        arguments = build_parser().parse_args(["serve", "--index", "out", "--device", "cpu"])
        self.assertEqual(arguments.part, "serve")
        self.assertEqual(arguments.device, "cpu")

    def test_eval_reads_the_questions_file(self):
        arguments = build_parser().parse_args(["eval", "--index", "out", "--questions", "q.yaml"])
        self.assertEqual(arguments.questions, Path("q.yaml"))

    def test_unknown_device_is_refused(self):
        self.assert_refused(["serve", "--index", "out", "--device", "tpu"])

    def test_missing_part_is_refused(self):
        self.assert_refused([])

    def test_serve_without_index_is_refused(self):
        self.assert_refused(["serve"])


class MainTests(unittest.TestCase):
    def test_unbuilt_part_fails_with_a_message_on_stderr(self):
        error_output = StringIO()
        with redirect_stderr(error_output):
            code = main(["index", "--input", "docs", "--index", "out"])
        self.assertEqual(code, 1)
        self.assertIn("index: not built yet", error_output.getvalue())

    def test_module_runs_as_a_program(self):
        # This runs cli.py the way a shell would, to check the
        # if __name__ == "__main__" block at the end of the file
        result = subprocess.run(
            [sys.executable, "-m", "docs_search_mcp.cli", "--help"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("{index,serve,eval}", result.stdout)


if __name__ == "__main__":
    unittest.main()
