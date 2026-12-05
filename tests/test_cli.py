"""Smoke tests."""

import pytest

from se_bibliography_math_ops.cli import main


def test_main(capsys: pytest.CaptureFixture[str]) -> None:
    """Verify that the command-line interface runs successfully."""
    assert main() == 0
    assert "Identity Preservation in Cryptographic Migration" in capsys.readouterr().out
