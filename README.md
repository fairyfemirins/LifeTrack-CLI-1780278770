# LifeTrack-CLI

A terminal-based life-tracking tool for habits, mood, and productivity.

![Demo](https://via.placeholder.com/600x400?text=LifeTrack-CLI+Demo)

## Features
- **Track anything**: Habits, mood, water intake, etc.
- **Daily/weekly summaries**: View trends in your terminal.
- **Export data**: Save to CSV/JSON for analysis.
- **Self-hosted**: No cloud required; data stored locally.

## Installation
```bash
pip install -r requirements.txt
```

## Usage
1. **Initialize the database**
   ```bash
   python -m lifetrack.cli init
   ```

2. **Add a metric**
   ```bash
   python -m lifetrack.cli add "water" "1"
   ```

3. **View summary**
   ```bash
   python -m lifetrack.cli summary --days 7
   ```

## Data Storage
- SQLite database at `~/.lifetrack.db`.
- Export to CSV/JSON (coming soon).

## License
MIT