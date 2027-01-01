import json
import os
import subprocess
from pathlib import Path
from datetime import datetime, timezone
from html import escape

ROOT = Path(__file__).resolve().parents[1]
USERNAME = "Jareth92"
OUTPUT = ROOT / "assets" / "github-stats.svg"

QUERY = """
query($login: String!) {
    user(login: $login) {
        contributionsCollection {
            totalCommitContributions
            totalPullRequestContributions
            contributionCalendar {
                totalContributions
            }
        }
    }
}
"""


def github_api(*args):
    result = subprocess.run(
        ["gh", "api", *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
        timeout=60,
    )
    data = json.loads(result.stdout)

    if isinstance(data, dict) and data.get("errors"):
        raise RuntimeError("GitHub API returned errors")

    return data


def collect():
    profile = github_api(f"users/{USERNAME}")

    graph = github_api(
        "graphql",
        "-f", f"query={QUERY}",
        "-f", f"login={USERNAME}",
    )

    c = graph["data"]["user"]["contributionsCollection"]

    return [
        ("Contributions", c["contributionCalendar"]["totalContributions"]),
        ("Commits", c["totalCommitContributions"]),
        ("Pull requests", c["totalPullRequestContributions"]),
        ("Repositories", profile["public_repos"]),
        ("Followers", profile["followers"]),
        ("Following", profile["following"]),
    ]


def render(metrics):
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="720" height="280" viewBox="0 0 720 280" '
        'role="img" aria-label="GitHub developer statistics">',
        '<rect width="720" height="280" rx="14" fill="#0D1117"/>',
        '<rect x="1" y="1" width="718" height="278" rx="14" '
        'fill="none" stroke="#382536"/>',
        '<g font-family="Segoe UI, Arial, sans-serif">',
        '<text x="24" y="34" font-size="22" font-weight="bold" '
        'fill="#F5B8D0">Jareth92 | Developer Analytics</text>',
        '<text x="24" y="55" font-size="12" '
        'fill="#9CA3AF">SAKURA EDITION</text>',
    ]

    for i, (label, value) in enumerate(metrics):
        x = 24 + (i % 3) * 228
        y = 72 + (i // 3) * 84

        parts.extend([
            f'<rect x="{x}" y="{y}" width="216" height="72" '
            'rx="8" fill="#19141F"/>',
            f'<text x="{x+16}" y="{y+33}" font-size="26" '
            f'font-weight="bold" fill="#F5B8D0">{int(value):,}</text>',
            f'<text x="{x+16}" y="{y+55}" font-size="13" '
            f'fill="#E6EDF3">{escape(label)}</text>',
        ])

    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    parts.extend([
        '<text x="360" y="263" text-anchor="middle" '
        'font-size="11" fill="#9CA3AF">'
        f'GitHub API | Snapshot {date} UTC | Contributions: past year'
        '</text>',
        '</g>',
        '</svg>',
    ])

    return "\n".join(parts)


def main():
    metrics = collect()
    svg = render(metrics)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    temporary = OUTPUT.with_suffix(".tmp")
    temporary.write_text(svg, encoding="utf-8")
    os.replace(temporary, OUTPUT)

    print(f"Generated: {OUTPUT}")


if __name__ == "__main__":
    main()