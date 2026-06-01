#!/usr/bin/env python3
import sys
sys.path.insert(0, '/home/femirins/projects/LifeTrack-CLI')

import pytest
from lifetrack.cli import DB_PATH
import sqlite3
import os

def setup_module():
    """Initialize test DB."""
    if DB_PATH.exists():
        os.remove(DB_PATH)
    from lifetrack.cli import init
    init([], standalone_mode=False)

def test_add_metric():
    """Test adding a metric."""
    from lifetrack.cli import add
    from click.testing import CliRunner
    runner = CliRunner()
    result = runner.invoke(add, ["water", "1"])
    assert result.exit_code == 0
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("SELECT * FROM metrics WHERE name = 'water'")
        row = cursor.fetchone()
    assert row[1] == "water"
    assert row[2] == "1"

def test_summary():
    """Test summary output."""
    from lifetrack.cli import summary
    from click.testing import CliRunner
    runner = CliRunner()
    result = runner.invoke(summary, ["--days", "1"])
    assert result.exit_code == 0
    assert "water" in result.output