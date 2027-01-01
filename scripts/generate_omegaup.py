import json
import os
from pathlib import Path
from datetime import datetime, timezone
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "omegaup-stats.svg"
USERNAME = "Jaretho"

API = (
    "https://omegaup.com/api/user/profile/"
    f"?username={USERNAME}"
)


def collect():
    request = Request(
        API,
        headers={"User-Agent": "Jareth92-Profile/1.0"},
    )

    with urlopen(request, timeout=20) as response:
        data = json.load(response)

    if data.get("status") != "ok":
        raise RuntimeError("omegaUp API error")

    if data.get("username") != USERNAME:
        raise RuntimeError("Unexpected username")

    rankinfo = data["rankinfo"]

    solved = rankinfo["problems_solved"]
    rank = rankinfo["rank"]

    if type(solved) is not int or solved < 0:
        raise ValueError("Invalid solved count")

    if type(rank) is not int or rank < 1:
        raise ValueError("Invalid rank")

    return solved, rank


def render(solved, rank):
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    return f"""<svg xmlns="http://www.w3.org/2000/svg"
 width="720" height="220" viewBox="0 0 720 220"
 role="img" aria-label="omegaUp competitive programming statistics">

 <rect width="720" height="220" rx="14" fill="#0D1117"/>
 <rect x="1" y="1" width="718" height="218" rx="14"
       fill="none" stroke="#382536"/>

 <g font-family="Segoe UI, Arial, sans-serif">

 <text x="24" y="34" font-size="22" font-weight="bold"
       fill="#F5B8D0">omegaUp | Jaretho</text>

 <text x="24" y="55" font-size="12"
       fill="#9CA3AF">COMPETITIVE PROGRAMMING</text>

 <rect x="24" y="72" width="330" height="88"
       rx="8" fill="#19141F"/>

 <rect x="366" y="72" width="330" height="88"
       rx="8" fill="#19141F"/>

 <text x="42" y="112" font-size="30" font-weight="bold"
       fill="#F5B8D0">{solved:,}</text>

 <text x="42" y="138" font-size="14"
       fill="#E6EDF3">Problems solved</text>

 <text x="384" y="112" font-size="30" font-weight="bold"
       fill="#F5B8D0">#{rank:,}</text>

 <text x="384" y="138" font-size="14"
       fill="#E6EDF3">Coder ranking</text>

 <text x="360" y="181" text-anchor="middle"
       font-size="12" fill="#F5B8D0">
       100+ Problems Achievement | C++ Specialist
 </text>

 <text x="360" y="205" text-anchor="middle"
       font-size="11" fill="#9CA3AF">
       omegaUp API | Snapshot {date} UTC
 </text>

 </g>
</svg>"""


def main():
    solved, rank = collect()
    svg = render(solved, rank)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    temporary = OUTPUT.with_suffix(".tmp")
    temporary.write_text(svg, encoding="utf-8")
    os.replace(temporary, OUTPUT)

    print(f"Generated: {OUTPUT}")
    print(f"Problems solved: {solved}")
    print(f"Coder rank: {rank}")


if __name__ == "__main__":
    main()