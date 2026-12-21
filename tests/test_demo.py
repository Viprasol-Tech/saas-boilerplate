"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com)."""

from __future__ import annotations

import pytest
from examples.demo import main


def test_demo_runs_end_to_end(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    out = capsys.readouterr().out
    assert "Organization: Startup Inc (plan=free)" in out
    assert "-> First Project" in out
    assert "Projects total=1 returned=1" in out
