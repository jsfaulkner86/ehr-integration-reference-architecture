"""Block client-identifying terms from this repository.

The list of terms is deliberately NOT stored in the repository (publishing it
would itself identify the client). It is read from, in order:
  1. --terms PATH
  2. the SCRUB_TERMS environment variable (newline-separated; set as a CI secret)
  3. ./.scrub-terms (git-ignored)

Exit codes: 0 clean, 1 hits found, 2 no terms available.
"""
import argparse
import os
import re
import subprocess
import sys

SKIP_DIRS = {".git", ".venv", ".superpowers", "node_modules", "__pycache__"}
SKIP_FILES = {".scrub-terms"}
_SEPARATORS = re.compile(r"[\s\-_]+")


def normalize(text: str) -> str:
    return _SEPARATORS.sub("", text.lower())


def find_hits(text: str, terms: list[str]) -> list[str]:
    haystack = normalize(text)
    return [term for term in terms if normalize(term) and normalize(term) in haystack]


def load_terms(path: str | None) -> list[str]:
    if path:
        raw = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    elif os.environ.get("SCRUB_TERMS"):
        raw = os.environ["SCRUB_TERMS"]
    elif os.path.exists(".scrub-terms"):
        raw = open(".scrub-terms", encoding="utf-8").read()
    else:
        raw = ""
    return [line.strip() for line in raw.splitlines() if line.strip()]


def _iter_files(paths: list[str]):
    for path in paths:
        if os.path.isfile(path):
            yield path
            continue
        for root, dirs, files in os.walk(path):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for name in files:
                if name not in SKIP_FILES:
                    yield os.path.join(root, name)


def _scan_files(paths: list[str], terms: list[str]) -> int:
    hits = 0
    for path in _iter_files(paths):
        try:
            lines = open(path, encoding="utf-8").read().splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        for number, line in enumerate(lines, 1):
            for term in find_hits(line, terms):
                print(f"{path}:{number}: {term}")
                hits += 1
    return hits


def _scan_history(terms: list[str]) -> int:
    log = subprocess.run(
        ["git", "log", "-p", "--all", "--format=commit %H"],
        capture_output=True, text=True, errors="replace", check=True,
    ).stdout
    hits, commit, current_file = 0, "?", "?"
    for line in log.splitlines():
        if line.startswith("commit "):
            commit = line.split()[1][:8]
        elif line.startswith("+++ ") or line.startswith("--- "):
            if line[4:] != "/dev/null":
                current_file = line[6:] if line[4:6] in ("a/", "b/") else line[4:]
        elif line.startswith(("+", "-")):
            for term in find_hits(line[1:], terms):
                print(f"{commit}:{current_file}: {term}")
                hits += 1
    return hits


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--terms", help="file with one banned term per line")
    parser.add_argument("--history", action="store_true", help="scan every commit")
    parser.add_argument("paths", nargs="*", default=["."])
    args = parser.parse_args(argv)

    terms = load_terms(args.terms)
    if not terms:
        print("scrub_check: no banned terms found (--terms, SCRUB_TERMS or .scrub-terms)", file=sys.stderr)
        return 2

    hits = _scan_history(terms) if args.history else _scan_files(args.paths, terms)
    if hits:
        print(f"scrub_check: {hits} hit(s)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
