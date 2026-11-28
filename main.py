#!/usr/bin/env python3
"""
git-pulse-cli: High-performance Terminal CLI for Developer Productivity,
Git Analytics & Project Metrics.

Author: Sameer Ahmed Ansari (@sameerahmedansari)
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta
from pathlib import Path
from typing import List


@dataclass
class RepoMetrics:
    repository: str
    window_days: int
    total_commits: int
    active_days: int
    longest_streak_days: int
    insertions: int
    deletions: int
    top_authors: List[dict]
    hotspot_files: List[dict]
    weekday_distribution: dict


def run_git(repo_path: Path, args: List[str]) -> str:
    proc = subprocess.run(
        ["git", "-C", str(repo_path), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"git {' '.join(args)} failed")
    return proc.stdout


def compute_longest_streak(dates: List[str]) -> int:
    if not dates:
        return 0
    parsed = sorted({datetime.strptime(d, "%Y-%m-%d").date() for d in dates})
    longest = current = 1
    for i in range(1, len(parsed)):
        if parsed[i] - parsed[i - 1] == timedelta(days=1):
            current += 1
            longest = max(longest, current)
        else:
            current = 1
    return longest


def analyze_repository(repo_path: Path, days: int, top_n: int) -> RepoMetrics:
    since_arg = f"--since={days}.days"
    log_raw = run_git(
        repo_path,
        ["log", since_arg, "--pretty=format:__COMMIT__|%an|%ad", "--date=short", "--numstat"],
    )

    authors: Counter[str] = Counter()
    hotspots: Counter[str] = Counter()
    weekdays: Counter[str] = Counter()
    commit_dates: List[str] = []
    total_commits = insertions = deletions = 0

    for line in log_raw.splitlines():
        if line.startswith("__COMMIT__|"):
            parts = line.split("|", 2)
            if len(parts) == 3:
                _, author, date_str = parts
                total_commits += 1
                authors[author] += 1
                commit_dates.append(date_str)
                try:
                    dt = datetime.strptime(date_str, "%Y-%m-%d")
                    weekdays[dt.strftime("%a")] += 1
                except ValueError:
                    pass
        elif "\t" in line:
            cols = line.split("\t")
            if len(cols) == 3:
                ins, dels, fname = cols
                if ins.isdigit():
                    insertions += int(ins)
                if dels.isdigit():
                    deletions += int(dels)
                hotspots[fname] += 1

    return RepoMetrics(
        repository=repo_path.resolve().name,
        window_days=days,
        total_commits=total_commits,
        active_days=len(set(commit_dates)),
        longest_streak_days=compute_longest_streak(commit_dates),
        insertions=insertions,
        deletions=deletions,
        top_authors=[{"author": a, "commits": c} for a, c in authors.most_common(top_n)],
        hotspot_files=[{"file": f, "changes": c} for f, c in hotspots.most_common(top_n)],
        weekday_distribution=dict(weekdays),
    )


def render_report(m: RepoMetrics) -> str:
    bar = "=" * 62
    sep = "-" * 62
    avg = (m.total_commits / m.active_days) if m.active_days else 0.0
    lines = [
        bar,
        f"  GIT-PULSE ANALYTICS  |  repo: {m.repository} (last {m.window_days}d)",
        bar,
        f"  Total Commits : {m.total_commits:<8}  Active Days : {m.active_days} / {m.window_days}",
        f"  Insertions    : +{m.insertions:<7}  Deletions   : -{m.deletions}",
        f"  Longest Streak: {m.longest_streak_days} days    Avg / Active: {avg:.1f} commits",
        sep,
        "  TOP CONTRIBUTORS",
    ]
    for idx, entry in enumerate(m.top_authors, 1):
        lines.append(f"  {idx}. {entry['author']:<28} ({entry['commits']} commits)")
    lines.append(sep)
    lines.append("  TOP HOTSPOT FILES")
    for idx, entry in enumerate(m.hotspot_files, 1):
        lines.append(f"  {idx}. {entry['file']:<28} ({entry['changes']} changes)")
    lines.append(bar)
    return "\n".join(lines)


def cli(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="git-pulse",
        description="High-performance terminal CLI for Git analytics & project metrics.",
    )
    parser.add_argument("--path", default=".", help="Path to local Git repository (default: .)")
    parser.add_argument("--days", type=int, default=30, help="Lookback window in days (default: 30)")
    parser.add_argument("--top", type=int, default=5, help="Number of top entries to show (default: 5)")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args(argv)

    repo_path = Path(args.path)
    if not (repo_path / ".git").exists():
        print(f"Error: '{repo_path}' is not a Git repository root.", file=sys.stderr)
        return 1

    try:
        metrics = analyze_repository(repo_path, args.days, args.top)
    except RuntimeError as exc:
        print(f"Git error: {exc}", file=sys.stderr)
        return 2

    if args.as_json:
        print(json.dumps(asdict(metrics), indent=2))
    else:
        print(render_report(metrics))
    return 0


if __name__ == "__main__":
    raise SystemExit(cli())
