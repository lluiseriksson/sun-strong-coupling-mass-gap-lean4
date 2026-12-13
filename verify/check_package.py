"""Cross-check the PDF, review map, recorded oracle lines and optional Git sources."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SPINE = Path(os.environ.get("SPINE_ROOT", "/srv/work/pc-main/eriksson-prog-spine"))


def check(ok, item):
    if not ok:
        raise SystemExit(f"Review mismatch: {item}")


def output(*args):
    return subprocess.check_output(args, cwd=ROOT, env=dict(os.environ, GIT_OPTIONAL_LOCKS="0"))


def read(name):
    return ROOT.joinpath(name).read_text(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", action="store_true", help="also read the pinned Git blobs")
    sources = parser.parse_args().sources
    review = read("READY_FOR_GEMINI_REVIEW.md")
    check("HELD" in review and "#1395" in review, "hold")
    for item in ("paper/main.pdf", "paper/main.tex",
                 "verify/verify_zero_float.py", "verify/tests/test_verify.py"):
        digest = sha256(ROOT.joinpath(item).read_bytes()).hexdigest()
        check(f"`{item}` | `{digest}`" in review, item)
    info = output("pdfinfo", "paper/main.pdf").decode()
    check(re.search(r"^Author:\s+Lluís Eriksson$", info, re.M), "author")
    pages = output("pdftotext", "-layout", "paper/main.pdf", "-").decode().split("\f")
    if not pages[-1].strip():
        pages.pop()
    check(len(pages) == 15 and "(A4)" in info, "A4 pagination")
    check(not re.search(r"[–—]|--|\\text(?:en|em)dash", read("paper/main.tex")), "TeX dashes")
    headers = []
    for page, content in enumerate(pages, 1):
        check(not re.search(r"[–—]|\?\?", content), f"PDF page {page}")
        for title in re.findall(r"^((?:Theorem|Lemma|Proposition) \d+) \(", content, re.M):
            headers.append((title, str(page)))
    check(len(headers) == 15, "numbered statements")
    log = ROOT.joinpath("paper/main.log")
    if log.exists():
        check(not re.search("warning:|overfull|underfull|missing character|^!",
                            log.read_text(), re.I | re.M), "final TeX log")

    specs = {}
    modules = []
    for line in read("verify/replay_lean.sh").splitlines():
        if re.fullmatch(r"\w+ spine-\S+ [0-9a-f]{40} \d+ \d+", line):
            tag, directory, commit, start, count = line.split()
            check(f"| {tag} | `{directory}` | `{commit}` |" in review, tag + " revision")
            path = ROOT.joinpath("verify", "oracles", tag + ".txt")
            check(f"`{sha256(path.read_bytes()).hexdigest()}`" in review, tag + " digest")
            text = path.read_text()
            names = re.findall(r"^'([^']+)' depends on axioms: ", text, re.M)
            check(len(names) == int(count) == len(set(names)), tag + " readout count")
            specs[tag] = SPINE.joinpath(directory), commit, text.splitlines()
            if sources:
                oracle = output("git", "-C", specs[tag][0], "show", commit + ":oracle_check.lean")
                check(sha256(oracle).hexdigest() in review, tag + " global oracle")
                commands = oracle.decode().splitlines()[int(start) - 1:]
                requested = [s.split()[-1] for s in commands if s.startswith("#print axioms ")]
                check(requested == names, tag + " oracle order")
                changed = output("git", "-C", specs[tag][0], "diff-tree",
                                 "--no-commit-id", "--name-only", "-r", commit,
                                 "--", "YangMills/*.lean").decode().splitlines()
                modules.extend(path.removesuffix(".lean").replace("/", ".") for path in changed)
    check(len(specs) == 4, "revision count")
    replay = read("verify/oracles/kernel-replay.txt").splitlines()
    check(len(replay) == len(set(replay)) == 52, "distinct kernel replays")
    if sources:
        check(sorted(replay) == sorted("replaying " + m for m in modules), "kernel modules")
    rows = []
    declarations = set()
    for line in review.splitlines():
        if not re.match(r"^\| (Theorem|Lemma|Proposition) \d+ \|", line):
            continue
        title, page, tag, loc, name, num = [v.strip(" `") for v in line.strip("|").split("|")]
        repo, commit, records = specs[tag]
        rows.append((title, page))
        check(name not in declarations, "duplicate " + name)
        declarations.add(name)
        check(records[int(num) - 1].startswith(f"'{name}' depends on axioms: "), name)
        if sources:
            file, number = loc.split(":")
            blob = output("git", "-C", repo, "show", commit + ":" + file)
            decl = blob.decode().splitlines()[int(number) - 1].split()
            check(decl[0] == "theorem" and name.endswith("." + decl[1]), loc)
    check(rows == headers, "PDF statement names, order and pages")
    print(f"PASS: {len(pages)} A4 pages, {len(rows)} unique statement mappings, {len(specs)} oracles")
    if sources:
        print("PASS: source locations, oracle hashes, focused names and 52 changed modules")


if __name__ == "__main__":
    main()
