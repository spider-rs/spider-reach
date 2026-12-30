"""Write the channel table in README.md from the installed program.

    python3 scripts/channels.py [path to spider-agent]
    python3 scripts/channels.py --check [path to spider-agent]

--check changes nothing and exits 1 when the table is out of date.
"""
import json
import subprocess
import sys
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- channels:start -->", "<!-- channels:end -->"
NAMES = {
    "web": "Web", "github": "GitHub", "youtube": "YouTube", "linkedin": "LinkedIn",
    "hackernews": "Hacker News", "instagram": "Instagram", "reddit": "Reddit", "x": "X",
    "facebook": "Facebook", "tiktok": "TikTok", "bilibili": "Bilibili",
    "xiaohongshu": "Xiaohongshu", "boss": "BOSS Zhipin", "v2ex": "V2EX",
    "xueqiu": "Xueqiu", "xiaoyuzhou": "Xiaoyuzhou",
}


def table(items):
    rows = ["| Site | What it reads | Command |", "| --- | --- | --- |"]
    waiting = []
    for item in items:
        name = NAMES.get(item["channel"], item["channel"])
        if not item["works"]:
            waiting.append(f"{name} {item['action']}")
            continue
        about = item["about"].replace("|", "\\|")
        rows.append(f"| {name} | {about} | `reach {item['channel']} {item['action']}` |")
    if waiting:
        rows += ["", "Not working yet: " + ", ".join(waiting) + "."]
    return "\n".join(rows)


def main():
    args = sys.argv[1:]
    check = "--check" in args
    args = [a for a in args if a != "--check"]
    program = args[0] if args else "spider-agent"
    out = subprocess.run([program, "reach", "channels", "--json"],
                         capture_output=True, text=True, check=True).stdout
    items = [i for i in json.loads(out)["items"] if i.get("type") == "channel"]
    if not items:
        sys.exit("the program listed no channels")
    text = README.read_text()
    head, rest = text.split(START, 1)
    tail = rest.split(END, 1)[1]
    new = f"{head}{START}\n{table(items)}\n{END}{tail}"
    if check:
        sys.exit(0 if new == text else 1)
    README.write_text(new)


main()
