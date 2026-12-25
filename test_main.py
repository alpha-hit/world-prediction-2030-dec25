"""Checks for the 2030 prediction entry: gate fit and determinism."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


def run_once(out_dir: str) -> bytes:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    result = subprocess.run(
        [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")],
        capture_output=True,
        env=env,
        check=True,
    )
    with open(os.path.join(out_dir, "entry.txt"), "rb") as fh:
        written = fh.read()
    assert result.stdout == written, "stdout and entry.txt must match"
    return written


def test_entry_fits_gate() -> None:
    line = main.validate(main.ENTRY)
    assert 1 <= len(line) <= 180
    assert "\n" not in line
    assert "2030" in line
    print(f"gate ok: {len(line)} chars, one line")


def test_deterministic() -> None:
    with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
        assert run_once(first) == run_once(second)
    print("deterministic ok: two runs byte-identical")


if __name__ == "__main__":
    test_entry_fits_gate()
    test_deterministic()
    print("all tests passed")
