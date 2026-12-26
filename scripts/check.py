#!/usr/bin/env python3
"""Check the prompt library and refresh the phrase list in the README.

    python3 scripts/check.py          check only (exit code 1 on problems)
    python3 scripts/check.py --write  also rewrite the README list
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "game-prompt-translator"
REFS = SKILL / "references"
README = ROOT / "README.md"
START, END = "<!-- phrases:start -->", "<!-- phrases:end -->"
REQUIRED = ["**Could mean**", "**Check first:**", "**Better prompt**", "Aim", "Keep:", "Done when:"]
MINIMUM = 50


def library():
    """Return [(file title, file name, [(heading, body), ...]), ...]."""
    out = []
    for path in sorted(REFS.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        parts = re.split(r'^## (?=")', text, flags=re.M)
        if len(parts) == 1:
            continue
        title = parts[0].splitlines()[0].lstrip("# ").split(":")[0]
        entries = [tuple(p.split("\n", 1)) for p in parts[1:]]
        out.append((title, path.name, entries))
    return out


def phrase_list(lib):
    lines = []
    for title, name, entries in lib:
        link = f"skills/game-prompt-translator/references/{name}"
        lines.append(f"**[{title}]({link})** ({len(entries)})  ")
        lines.append(" · ".join(h.strip() for h, _ in entries) + "\n")
    return "\n".join(lines).strip()


def main():
    problems = []
    lib = library()
    total = sum(len(e) for _, _, e in lib)
    if total < MINIMUM:
        problems.append(f"only {total} prompts, expected at least {MINIMUM}")

    seen = {}
    for _, name, entries in lib:
        for heading, body in entries:
            for part in REQUIRED:
                if part not in body:
                    problems.append(f"{name}: {heading} is missing {part}")
            if body.count("```text") < 1 or body.count("```") != 2 * body.count("```text"):
                problems.append(f"{name}: {heading} needs its prompt in a closed ```text block")
            for phrase in re.findall(r'"([^"]+)"', heading):
                key = phrase.lower()
                if key in seen:
                    problems.append(f'"{phrase}" is a heading in both {seen[key]} and {name}')
                seen[key] = name

    skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"---\n(.*?)\n---\n", skill, re.S)
    desc = re.search(r"^description: (.+)$", front.group(1), re.M).group(1)
    if len(desc) > 1024:
        problems.append(f"description is {len(desc)} characters, the limit is 1024")
    if len(skill.splitlines()) > 500:
        problems.append("SKILL.md is over 500 lines")
    linked = set(re.findall(r"references/([\w-]+\.md)", skill))
    actual = {p.name for p in REFS.glob("*.md")}
    problems += [f"SKILL.md never links {n}" for n in sorted(actual - linked)]
    problems += [f"SKILL.md links missing file {n}" for n in sorted(linked - actual)]

    readme = README.read_text(encoding="utf-8")
    block = f"{START}\n{phrase_list(lib)}\n{END}"
    updated = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: block, readme, flags=re.S)
    if updated != readme:
        if "--write" in sys.argv:
            README.write_text(updated, encoding="utf-8")
            print("README phrase list updated")
        else:
            problems.append("README phrase list is out of date, run with --write")
    if f"{total} prompts" not in readme:
        problems.append(f"README should say {total} prompts")

    for p in problems:
        print("PROBLEM:", p)
    print(f"{total} prompts in {len(lib)} files, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
