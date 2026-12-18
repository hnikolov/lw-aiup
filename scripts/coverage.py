#!/usr/bin/env python3
"""lw-aiup coverage: which acceptance criteria are verified, and how.

Reads the criteria from docs/features/F*.md, finds criterion IDs in the test files, and prints one line per
criterion. With --run it also runs pytest and reports pass/fail per criterion.

  python coverage.py                 # all areas, presence only
  python coverage.py F02 F05         # selected areas
  python coverage.py --run           # also run pytest and map results
  python coverage.py --format md     # Markdown table (for release notes)

A test refers to a criterion by `F02.3` (docstring, comment) or `f02_3` (test name). Exit code 1 when there are
problems: an unplanned [auto] criterion without a test, a failing test, a test for an unknown criterion, or a
malformed criterion line. Standard library only.
"""

import argparse
import ast
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

CRITERION = re.compile(r"^\s*[-*]\s+\*\*(F\d+\.\d+)\*\*\s*(.*)$")
TAG = re.compile(r"\[(auto|agent|manual)\]")
TEST_REF = re.compile(r"(?<![A-Za-z0-9])[Ff](\d+)[._](\d+)(?!\d)")
TEST_SUFFIXES = {".py", ".js", ".mjs", ".ts", ".c", ".cc", ".cpp", ".cxx", ".h", ".hpp"}


def norm(area, num):
    """Canonical ID: F02.3 (area at least two digits)."""
    return f"F{int(area):02d}.{int(num)}"


def parse_features(docs):
    criteria, problems = {}, []
    files = sorted((docs / "features").glob("F*.md"))
    if not files:
        problems.append(f"no feature files found in {docs / 'features'}")
    for path in files:
        file_area = re.match(r"F(\d+)", path.name)
        # Collect each criterion with its indented continuation lines (but not its Steps:/Expected: lines).
        blocks = []
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            m = CRITERION.match(line)
            if m:
                blocks.append([lineno, *m.groups()])
            elif blocks and line[:1] in (" ", "\t") and line.strip() and blocks[-1] is not None:
                if line.strip().startswith(("Steps:", "Expected:")):
                    blocks.append(None)  # end of the criterion sentence; ignore the manual steps
                else:
                    blocks[-1][2] += " " + line.strip()
            elif blocks and blocks[-1] is not None:
                blocks.append(None)
        for block in filter(None, blocks):
            lineno, cid_raw, text = block
            area, num = cid_raw[1:].split(".")
            cid = norm(area, num)
            where = f"{path.name}:{lineno}"
            tags = TAG.findall(text)
            if len(tags) != 1:
                problems.append(f"{where} {cid}: needs exactly one of [auto] [agent] [manual], found {len(tags)}")
            if file_area and int(file_area.group(1)) != int(area):
                problems.append(f"{where} {cid}: ID does not match the file's area")
            if cid in criteria:
                problems.append(f"{where} {cid}: duplicate ID (also {criteria[cid]['where']})")
                continue
            criteria[cid] = {
                "tag": tags[0] if tags else "?",
                "planned": "(planned)" in text,
                "inferred": "(inferred)" in text,
                "bug": "[BUG?]" in text,
                "text": TAG.sub("", text).replace("(planned)", "").replace("(inferred)", "").strip(),
                "where": where,
                "area": f"F{int(area):02d}",
            }
    areas = [f"F{int(m.group(1)):02d}" for m in (re.match(r"F(\d+)", p.name) for p in files) if m]
    return criteria, problems, areas


def test_files(test_dirs):
    for d in test_dirs:
        if d.is_file():
            yield d
        elif d.is_dir():
            for root, dirs, files in os.walk(d):
                dirs[:] = [x for x in dirs if not x.startswith(".") and x not in ("node_modules", "__pycache__")]
                for f in files:
                    p = Path(root) / f
                    if p.suffix in TEST_SUFFIXES and f != "conftest.py":
                        yield p


def scan_tests(test_dirs):
    """refs: ID -> set of 'file' locations; funcs: (file stem, function) -> set of IDs (Python only)."""
    refs, funcs = {}, {}
    for path in test_files(test_dirs):
        try:
            source = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for m in TEST_REF.finditer(source):
            refs.setdefault(norm(*m.groups()), set()).add(path.as_posix())
        if path.suffix == ".py":
            try:
                tree = ast.parse(source)
            except SyntaxError:
                continue
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
                    text = node.name + " " + (ast.get_docstring(node) or "")
                    ids = {norm(*m.groups()) for m in TEST_REF.finditer(text)}
                    if ids:
                        funcs.setdefault((path.stem, node.name), set()).update(ids)
    return refs, funcs


def run_pytest(test_dirs):
    """Run pytest once; return (file stem, function) -> 'pass' | 'skip' | 'fail' | 'error', and pytest's exit code.

    'error' means the test could not run (fixture or setup broke, e.g. no browser installed); 'fail' means it ran
    and an assertion failed.
    """
    fd, xml_path = tempfile.mkstemp(suffix=".xml")
    os.close(fd)
    try:
        cmd = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--junitxml={xml_path}",
               *[str(d) for d in test_dirs]]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode not in (0, 1):
            sys.stderr.write(proc.stdout[-3000:] + proc.stderr[-3000:])
        results = {}
        try:
            root = ET.parse(xml_path).getroot()
        except ET.ParseError:
            return results, proc.returncode
        rank = {"pass": 0, "skip": 1, "fail": 2, "error": 3}
        for case in root.iter("testcase"):
            stem = case.get("classname", "").split(".")
            name = re.sub(r"\[.*\]$", "", case.get("name", ""))
            if case.find("error") is not None:
                outcome = "error"
            elif case.find("failure") is not None:
                outcome = "fail"
            elif case.find("skipped") is not None:
                outcome = "skip"
            else:
                outcome = "pass"
            # classname is "tests.test_x" or "tests.test_x.TestClass": try each part as the file stem.
            for part in stem:
                key = (part, name)
                if rank[outcome] >= rank[results.get(key, "pass")]:
                    results[key] = outcome
        return results, proc.returncode
    finally:
        os.unlink(xml_path)


def status_of(cid, c, refs, funcs, results):
    if c["tag"] == "?":
        return "NO TAG", True
    if c["inferred"]:
        return "inferred", False
    if c["tag"] == "agent":
        return ("planned" if c["planned"] else "agent check"), False
    if c["tag"] == "manual":
        return ("planned" if c["planned"] else "manual check"), False
    has_test = cid in refs
    if c["planned"]:
        return ("planned, but test exists" if has_test else "planned"), False
    if not has_test:
        if c["bug"]:
            return "no test (suspected bug)", False  # [BUG?] behaviour must not be locked in by a test
        return "MISSING TEST", True
    if results is None:
        return "test found", False
    outcomes = {results[k] for k, ids in funcs.items() if cid in ids and k in results}
    if "error" in outcomes:
        return "ERROR (test could not run)", True
    if "fail" in outcomes:
        return "FAIL", True
    if "pass" in outcomes:
        return "pass", False
    if "skip" in outcomes:
        return "skipped", False
    return "test found, no result", False


def main():
    ap = argparse.ArgumentParser(description="lw-aiup acceptance criteria coverage")
    ap.add_argument("areas", nargs="*", help="limit to these areas, e.g. F02 F05")
    ap.add_argument("--docs", default="docs", type=Path)
    ap.add_argument("--tests", default=[Path("tests")], type=Path, nargs="+", help="test folders or files")
    ap.add_argument("--run", action="store_true", help="run pytest and report pass/fail per criterion")
    ap.add_argument("--format", choices=["text", "md"], default="text")
    args = ap.parse_args()

    criteria, problems, areas = parse_features(args.docs)
    refs, funcs = scan_tests(args.tests)
    results = None
    if args.run:
        results, code = run_pytest(args.tests)
        if code not in (0, 1):
            problems.append(f"pytest did not complete (exit code {code})")

    for cid in sorted(set(refs) - set(criteria)):
        problems.append(f"test refers to unknown criterion {cid}: {', '.join(sorted(refs[cid]))}")

    wanted = {f"F{int(a.upper().lstrip('F')):02d}" for a in args.areas}
    rows, counts, warnings = [], {}, []
    for cid in sorted(criteria, key=lambda x: tuple(int(p) for p in x[1:].split("."))):
        c = criteria[cid]
        if wanted and c["area"] not in wanted:
            continue
        status, bad = status_of(cid, c, refs, funcs, results)
        if c["bug"] and "suspected bug" not in status:
            status += " [BUG?]"
        if bad and c["tag"] != "?":
            problems.append(f"{cid} {status.lower()}: {c['where']}")
        if status.startswith("planned, but"):
            warnings.append(f"{cid} is (planned) but already has a test: implemented, or test written ahead?")
        counts[status] = counts.get(status, 0) + 1
        rows.append((cid, c["tag"], status, c["text"]))

    if args.format == "md":
        print("| ID | Tag | Status | Criterion |\n|---|---|---|---|")
        for cid, tag, status, text in rows:
            print(f"| {cid} | {tag} | {status} | {text.replace('|', '/')} |")
    else:
        width = max((len(r[2]) for r in rows), default=6)
        area = None
        for cid, tag, status, text in rows:
            if cid.split(".")[0] != area:
                area = cid.split(".")[0]
                print(f"\n{area}")
            short = text if len(text) <= 70 else text[:67] + "..."
            print(f"  {cid:<7} {tag:<6} {status:<{width}}  {short}")
        print("\nSummary: " + (", ".join(f"{n} {s}" for s, n in sorted(counts.items())) or "no criteria"))

    empty = sorted(a for a in areas if (not wanted or a in wanted) and not any(c["area"] == a for c in criteria.values()))
    if empty:
        print("\nAreas without criteria yet: " + ", ".join(empty))
    if warnings:
        print("\nWarnings:")
        for w in warnings:
            print(f"  - {w}")
    if any("could not run" in p for p in problems):
        problems.append("tests could not run: check the setup (python -m pip install -r tests/requirements-dev.txt; "
                        "python -m playwright install chromium) and run python -m pytest to see the error")
    if problems:
        print("\nProblems:")
        for p in problems:
            print(f"  - {p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
