#!/usr/bin/env python3
"""
demo_repo.py -- Create a sample git repo with rich commit history.

Use this to see commit-beat's full feature set (hourly rhythm, day-of-week
breakdown, monthly trend, contributor ranking, pulse summary) without needing
a real project with years of git history.

Usage:
    python3 demo_repo.py
    python3 commit_beat.py /tmp/commit-beat-demo-xxx --title "Demo Project"
"""
import os, subprocess, sys, random, tempfile
from datetime import datetime, timedelta

AUTHORS = ["alice", "bob", "charlie", "diana", "eve"]
COMMIT_TYPES = ["feat", "fix", "docs", "refactor", "test", "chore", "perf"]
FEATS = [
    "add user login endpoint", "implement search filter",
    "add dark mode toggle", "support file upload",
    "add pagination component", "implement websocket notifications",
]
FIXES = [
    "fix null pointer in parser", "correct off-by-one in loop",
    "fix race condition in scheduler", "patch memory leak in cache",
]
DOCS = ["update API reference", "add contributing guide", "write quickstart tutorial"]
REFS = ["split monolith into modules", "extract validation logic", "simplify error handling"]


def pick(arr):
    return random.choice(arr)


def make_commit(repo_dir, dt, author, subject):
    fname = pick(["src/main.py", "src/utils.py", "tests/test_main.py", "README.md"])
    fpath = os.path.join(repo_dir, fname)
    os.makedirs(os.path.dirname(fpath), exist_ok=True)
    with open(fpath, "a") as f:
        f.write("# change at " + dt.isoformat() + "\n")
    env = os.environ.copy()
    ts = dt.strftime("%Y-%m-%dT%H:%M:%S")
    env["GIT_AUTHOR_DATE"] = ts
    env["GIT_COMMITTER_DATE"] = ts
    env["GIT_AUTHOR_NAME"] = author
    env["GIT_AUTHOR_EMAIL"] = author + "@example.com"
    env["GIT_COMMITTER_NAME"] = author
    env["GIT_COMMITTER_EMAIL"] = author + "@example.com"
    subprocess.run(["git", "add", "-A"], cwd=repo_dir, capture_output=True, env=env)
    subprocess.run(["git", "commit", "-m", subject],
                   cwd=repo_dir, capture_output=True, env=env)


def generate_demo_repo(output_dir=None):
    """Create a demo git repo with ~6 months of simulated commits."""
    if output_dir is None:
        output_dir = tempfile.mkdtemp(prefix="commit-beat-demo-")
    else:
        os.makedirs(output_dir, exist_ok=True)

    subprocess.run(["git", "init"], cwd=output_dir, capture_output=True)
    subprocess.run(["git", "config", "user.email", "demo@example.com"],
                   cwd=output_dir, capture_output=True)
    subprocess.run(["git", "config", "user.name", "demo"],
                   cwd=output_dir, capture_output=True)

    now = datetime.now()
    random.seed(42)
    for i in range(200):
        days_ago = random.randint(0, 180) * (1.0 - i / 400.0)
        dt = now - timedelta(days=days_ago,
                             hours=random.randint(0, 23),
                             minutes=random.randint(0, 59))
        author = pick(AUTHORS)
        t = pick(COMMIT_TYPES)
        if t == "feat":
            subject = "feat: " + pick(FEATS)
        elif t == "fix":
            subject = "fix: " + pick(FIXES)
        elif t == "docs":
            subject = "docs: " + pick(DOCS)
        elif t == "refactor":
            subject = "refactor: " + pick(REFS)
        else:
            subject = t + ": " + pick(FEATS + FIXES)
        make_commit(output_dir, dt, author, subject)

    result = subprocess.run(["git", "rev-list", "--count", "HEAD"],
                            cwd=output_dir, capture_output=True, text=True)
    n_commits = result.stdout.strip()
    print("Demo repo created at: " + output_dir)
    print("Total commits: " + n_commits)
    print()
    print("Run commit-beat against it:")
    print("  python3 commit_beat.py " + output_dir + " --title \"Demo Project\"")
    return output_dir


if __name__ == "__main__":
    repo = generate_demo_repo()
    print("\nDemo repo: " + repo)
