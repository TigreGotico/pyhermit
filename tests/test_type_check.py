"""The type check that CI runs, as a test of the source tree."""

import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("mypy")


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="pyhermit#10")
def test_mypy_strict_passes_on_src() -> None:
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "src/hermit", "--strict"],
        cwd=root,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout[-2000:] + result.stderr[-2000:]
