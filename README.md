# ⚡ git-pulse-cli

> **Author:** Sameer Ahmed Ansari ([@sameerahmedansari](https://github.com/sameerahmedansari))

High-performance Terminal CLI for Developer Productivity, Git Analytics & Project Metrics — **Built by Sameer Ahmed Ansari**.

**git-pulse** analyzes local Git repositories in milliseconds using streamed `git log` parsing to surface commit velocity, contributor impact, file churn hotspots, and coding-hour heatmaps without external API calls.

---

## ✨ Features

- **Zero-Overhead Streaming Parser**: Streams `git log` directly via `subprocess` with minimal memory footprint even on large monorepos.
- **Commit Velocity & Streak Metrics**: Tracks daily/weekly commit cadence, active coding days, and longest commit streaks.
- **File Churn & Hotspot Detection**: Identifies the most frequently modified files and codebases' highest-change modules.
- **Contributor & Time-of-Day Breakdown**: Summarizes top contributors, commits by weekday, and peak productivity hours.
- **Machine-Readable Exports**: Supports both human-readable terminal tables and `--json` output for CI dashboards.

---

## 📦 Installation

```bash
git clone https://github.com/sameerahmedansari/git-pulse-cli.git
cd git-pulse-cli
pip install -r requirements.txt
pip install -e .
```

---

## 🚀 Usage

```bash
# Analyze the current repository over the last 30 days
git-pulse --path . --days 30 --top 5

# Export structured metrics as JSON
git-pulse --path /path/to/repo --days 90 --json

# Or invoke directly without installing
python main.py --path . --days 30
```

---

## 📊 Sample Output

See [`samples/sample_output.txt`](samples/sample_output.txt) for a full terminal report preview:

```text
============================================================
  GIT-PULSE ANALYTICS  |  repo: innovex-core  (last 30d)
============================================================
  Total Commits : 48        Active Days : 14 / 30
  Insertions    : +4,210    Deletions   : -890
  Longest Streak: 6 days    Avg / Active: 3.4 commits
------------------------------------------------------------
  TOP HOTSPOT FILES
  1. js/app.js                  (11 commits)
  2. index.html                 ( 9 commits)
  3. js/tracks/agri_tech.js     ( 7 commits)
============================================================
```

---

## 📁 Repository Structure

```
git-pulse-cli/
├── main.py                    # Core CLI & streaming Git log analytics engine
├── setup.py                   # Setuptools package configuration & console entrypoint
├── requirements.txt           # Python runtime & dev dependencies
├── samples/
│   └── sample_output.txt      # Sample terminal analytics output
└── README.md
```

---
*Built by Sameer Ahmed Ansari*
