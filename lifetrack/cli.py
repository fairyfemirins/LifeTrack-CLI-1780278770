#!/usr/bin/env python3
"""
LifeTrack-CLI: A terminal-based life-tracking tool.

Features:
  - Track habits, mood, and custom metrics.
  - Daily/weekly summaries.
  - Export data to CSV/JSON.
"""

import click
import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path

# Database setup
DB_PATH = Path.home() / ".lifetrack.db"

@click.group()
def cli():
    """Track your life from the terminal."""
    pass

@cli.command()
def init():
    """Initialize the database."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            value TEXT,
            date TEXT NOT NULL
        )
        """)
    click.echo(f"Database initialized at {DB_PATH}")

@cli.command()
@click.argument("name")
@click.argument("value")
def add(name: str, value: str):
    """Add a new metric entry."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO metrics (name, value, date) VALUES (?, ?, ?)",
            (name, value, datetime.now().strftime("%Y-%m-%d"))
        )
    click.echo(f"Added: {name} = {value}")

@cli.command()
@click.option("--days", default=7, help="Number of days to summarize.")
def summary(days: int):
    """Show a summary of tracked metrics."""
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql(
            f"SELECT * FROM metrics WHERE date >= date('now', '-{days} days')",
            conn
        )
    if df.empty:
        click.echo("No data found.")
        return
    click.echo(df.to_markdown(index=False))

if __name__ == "__main__":
    cli()