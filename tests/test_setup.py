"""Exercise setup.sh without running chmod, sudo, or cp on the host."""

from pathlib import Path
import subprocess
import tempfile
import unittest


SETUP = Path(__file__).resolve().parents[1] / "setup.sh"


class SetupTests(unittest.TestCase):
    def run_setup(self, shell, chmod_status=0, sudo_status=0, missing_chmod=False):
        with tempfile.TemporaryDirectory(prefix="usual-work-shell-test-") as directory:
            root = Path(directory).resolve()
            (root / "scripts").mkdir()
            (root / "scripts" / "sample.sh").write_text("# fixture only\n")
            (root / "scripts" / "support").mkdir()
            binary = root / "bin"
            binary.mkdir()
            for name in ("chmod", "sudo"):
                if name == "chmod" and missing_chmod:
                    continue
                stub = binary / name
                stub.write_text(
                    "#!/bin/sh\n"
                    + "printf '%s|%s' '" + name + "' \"$PWD\" >> \"$CALLS\"\n"
                    + "printf '|%s' \"$@\" >> \"$CALLS\"\n"
                    + "printf '\\n' >> \"$CALLS\"\n"
                    + "exit \"$" + name.upper() + "_STATUS\"\n"
                )
                stub.chmod(0o700)
            log = root / "calls"
            result = subprocess.run(
                [shell, str(SETUP)], cwd=root, capture_output=True, text=True,
                env={"PATH": str(binary), "CALLS": str(log),
                     "CHMOD_STATUS": str(chmod_status), "SUDO_STATUS": str(sudo_status)},
                timeout=10,
            )
            calls = log.read_text().splitlines() if log.exists() else []
            expected = [
                "chmod|" + str(root) + "|+x|./scripts/sample.sh",
                "sudo|" + str(root) + "|cp|-rf|./scripts/sample.sh|./scripts/support|/usr/local/bin/",
            ]
            return result, calls, expected

    def test_success_preserves_commands_and_output(self):
        for shell in ("/bin/bash", "/bin/sh"):
            with self.subTest(shell=shell):
                result, calls, expected = self.run_setup(shell)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(calls, expected)
                self.assertEqual(result.stdout,
                                 "Let's install the usual work shell\nFinish install ok\n")

    def test_chmod_failure_stops_before_copy(self):
        for shell in ("/bin/bash", "/bin/sh"):
            with self.subTest(shell=shell):
                result, calls, expected = self.run_setup(shell, chmod_status=7)
                self.assertEqual(result.returncode, 7, result.stdout)
                self.assertEqual(calls, expected[:1])
                self.assertNotIn("Finish install ok", result.stdout)

    def test_copy_failure_preserves_exit_status(self):
        for shell in ("/bin/bash", "/bin/sh"):
            with self.subTest(shell=shell):
                result, calls, expected = self.run_setup(shell, sudo_status=9)
                self.assertEqual(result.returncode, 9, result.stdout)
                self.assertEqual(calls, expected)
                self.assertNotIn("Finish install ok", result.stdout)

    def test_missing_chmod_does_not_run_copy(self):
        for shell in ("/bin/bash", "/bin/sh"):
            with self.subTest(shell=shell):
                result, calls, _ = self.run_setup(shell, missing_chmod=True)
                self.assertEqual(result.returncode, 127, result.stdout)
                self.assertEqual(calls, [])
                self.assertNotIn("Finish install ok", result.stdout)


if __name__ == "__main__":
    unittest.main()
